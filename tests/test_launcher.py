"""Isolated launcher contracts: never start graphical applications or agents."""
import os
import json
import re
import shutil
from pathlib import Path
import subprocess
import tempfile
import unittest

HELPER = Path(__file__).resolve().parents[1] / "packaging/archlinux/src/usr/bin/argvus-ai"

class Launcher(unittest.TestCase):
    def setUp(self):
        Path("/tmp/argvus").mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir="/tmp/argvus")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.env = dict(os.environ, HOME=str(self.root), PATH=str(self.root), ARGVUS_SYSTEM_CONFIG=str(self.root), LOG=str(self.root / "log"))
        self.stub("argvus", 'if [ "$1" = ferret ] && [ "${2:-}" = --help ]; then exit "${FERRET_UNSUPPORTED:-1}"; fi; if [ "$1" = mind ] && [ "${2:-}" = --help ]; then exit "${MIND_UNSUPPORTED:-1}"; fi; if [ "$1" = prompt ] && [ "${2:-}" = --help ]; then exit "${PROMPT_UNSUPPORTED:-0}"; fi; if [ "$1" = i18n ]; then /usr/bin/printf "%s" "${TRANSLATION:-$4}"; exit 0; fi; /usr/bin/printf "%s\\n" "$@" > "$LOG"; exit "${TERMINAL_STATUS:-0}"')

        (self.root / "jq").symlink_to(shutil.which("jq"))
        self.stub("id", 'echo "${FAKE_UID:-1000}"')
        self.native = self.root / ".local/bin/claude"
        self.stub("mise", 'echo called > "$HOME/mise-log"; exit 99')

    def stub(self, name, body="exit 0"):
        path = self.native if name == "claude" else self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("#!/bin/sh\n" + body + "\n")
        path.chmod(0o755)

    def run_helper(self, *args):
        return subprocess.run([str(HELPER), *args], env=self.env, capture_output=True, text=True)

    def test_local_chat_prefers_current_command(self):
        self.env.update(FERRET_UNSUPPORTED="0", MIND_UNSUPPORTED="0")
        self.assertEqual(self.run_helper("list", "--all").stdout.splitlines(), ["ferret"])
        for agent in ("ferret", "mind", "prompt"):
            self.assertEqual(self.run_helper("launch", agent).returncode, 0)
            self.assertEqual((self.root / "log").read_text().splitlines(), ["tui-terminal", "--class", "argvus-ai", "--term", "kitty", "--profile", "ai-agents", "--title", "ARGVUS AI Agents", "--", "argvus", "tui-terminal", "--frame", "AI Agents", "footer.close"] + ["argvus", agent])
        self.env["FERRET_UNSUPPORTED"] = "1"
        self.assertEqual(self.run_helper("list", "--all").stdout.splitlines(), ["mind"])

    def test_availability(self):
        for commands in [(), ("opencode",), ("codex",), ("claude",), ("opencode", "codex", "claude"), ("agy",), ("qwen",), ("gemini",)]:
            with self.subTest(commands=commands):
                for name in ("opencode", "codex", "claude", "agy", "qwen", "gemini"):
                    (self.native if name == "claude" else self.root / name).unlink(missing_ok=True)
                for name in commands:
                    self.stub(name)
                result = self.run_helper("list")
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stdout.splitlines(), list(commands))

    def test_direct_launch_for_each_agent(self):
        for command in ("opencode", "codex", "claude", "agy", "qwen", "gemini"):
            self.stub(command)
            self.assertEqual(self.run_helper("launch", command).returncode, 0)
            expected = ["tui-terminal", "--class", "argvus-ai", "--term", "kitty", "--profile", "ai-agents", "--title", "ARGVUS AI Agents", "--", "argvus", "tui-terminal", "--frame", "AI Agents", "footer.close"] + ([str(HELPER), "run-claude"] if command == "claude" else [str(self.root / command)])
            self.assertEqual((self.root / "log").read_text().splitlines(), expected)

    def test_agy_default_install_and_unavailable(self):
        self.assertNotEqual(self.run_helper("launch", "agy").returncode, 0)
        path = self.root / ".local/bin/agy"
        path.parent.mkdir(parents=True)
        path.write_text("#!/bin/sh\nexit 0\n")
        self.assertNotIn("agy", self.run_helper("list").stdout)
        path.chmod(0o755)
        self.assertIn("agy", self.run_helper("list").stdout)
        self.assertEqual(self.run_helper("launch", "agy").returncode, 0)
        self.assertEqual((self.root / "log").read_text().splitlines()[-1], str(path))

    def test_new_agents_first_launch_and_failure(self):
        for name, command in [("hermes", "hermes"), ("cursor", "agent"), ("kimi", "kimi")]:
            with self.subTest(agent=name):
                self.stub(command)
                result = self.run_helper("run-external", name)
                self.assertEqual(result.returncode, 0, result.stderr)
                (self.root / command).unlink()
                self.stub("mktemp", 'printf "%s" "$HOME/installer"')
                self.stub("curl", 'exit 8')
                self.stub("rm", 'exit 0')
                self.assertNotEqual(self.run_helper("run-external", name).returncode, 0)
                self.env["FAKE_UID"] = "0"
                self.assertNotEqual(self.run_helper("run-external", name).returncode, 0)
                self.env["FAKE_UID"] = "1000"

    def test_kimi_native_install_is_reused(self):
        path = self.root / ".kimi-code/bin/kimi"
        path.parent.mkdir(parents=True)
        path.write_text("#!/bin/sh\nexit 0\n")
        path.chmod(0o755)
        self.stub("curl", 'exit 99')
        self.assertIn("kimi", self.run_helper("list").stdout)
        self.assertEqual(self.run_helper("run-external", "kimi").returncode, 0)

    def test_interactive_uninstall_passes_only_managed_agents_to_gtk(self):
        managed = self.root / ".local/state/argvus/ai-managed"
        managed.mkdir(parents=True)
        record = managed / "kimi"
        record.write_text(str(self.root / ".local/bin/kimi"))
        (managed / "unknown").touch()
        result = self.run_helper("uninstall")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.root / "log").read_text().splitlines(), [
            "ai-agents", "--uninstall", "kimi",
        ])
        self.assertTrue(record.exists())

    def test_uninstall_adopts_only_legacy_cursor_vendor_layout(self):
        target = self.root / ".local/share/cursor-agent/versions/test/cursor-agent"
        target.parent.mkdir(parents=True)
        target.write_text("#!/bin/sh\nexit 0\n")
        target.chmod(0o755)
        launcher = self.root / ".local/bin/agent"
        launcher.parent.mkdir(parents=True)
        launcher.symlink_to(target)
        self.stub("readlink", 'if [ "$1" = "-f" ]; then /usr/bin/readlink -f "$2"; else exit 1; fi')
        self.stub("rm", 'exec /usr/bin/rm "$@"')
        result = self.run_helper("uninstall", "cursor")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(launcher.exists())
        self.assertFalse((self.root / ".local/share/cursor-agent").exists())

    def test_uninstall_refuses_unrecognized_cursor_binary(self):
        self.stub("agent")
        result = self.run_helper("uninstall", "cursor")
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue((self.root / "agent").exists())

    def test_menu_without_agents_still_offers_prompt(self):
        self.assertEqual(self.run_helper("menu").returncode, 0)
        self.assertEqual((self.root / "log").read_text().splitlines(), ["ai-agents", "--selector", "prompt"])

    def test_menu_forwards_available_ids_and_selector_failure(self):
        self.stub("opencode")
        self.stub("gemini")
        self.assertEqual(self.run_helper("menu").returncode, 0)
        self.assertEqual((self.root / "log").read_text().splitlines(), [
            "ai-agents", "--selector", "prompt", "opencode", "gemini",
        ])
        self.env["TERMINAL_STATUS"] = "2"
        self.assertEqual(self.run_helper("menu").returncode, 1)

    def test_tui_menu_forwards_the_interface_and_candidate_ids(self):
        self.stub("codex")
        self.assertEqual(self.run_helper("menu", "--tui").returncode, 0)
        self.assertEqual((self.root / "log").read_text().splitlines(), [
            "ai-agents", "--tui", "--selector", "prompt", "codex",
        ])

    def test_prompt_launch_and_listing(self):
        self.assertEqual(self.run_helper("launch", "prompt").returncode, 0)
        self.assertEqual((self.root / "log").read_text().splitlines()[-2:], ["argvus", "prompt"])
        self.assertNotIn("prompt", self.run_helper("list").stdout.splitlines())
        self.assertIn("prompt", self.run_helper("list", "--all").stdout.splitlines())

    def test_older_master_keeps_agent_menu_available(self):
        self.env["PROMPT_UNSUPPORTED"] = "1"
        self.stub("opencode")
        self.assertEqual(self.run_helper("menu").returncode, 0)
        self.assertEqual((self.root / "log").read_text().splitlines(), [
            "ai-agents", "--selector", "opencode",
        ])
        self.assertNotIn("prompt", self.run_helper("list", "--all").stdout.splitlines())

    def test_invalid(self):
        self.assertEqual(self.run_helper("launch", "bad; touch injected").returncode, 2)
        self.assertEqual(self.run_helper("unknown").returncode, 2)

    def test_terminal_failure(self):
        self.stub("codex")
        self.env["TERMINAL_STATUS"] = "7"
        self.assertEqual(self.run_helper("launch", "codex").returncode, 1)

    def test_removed_and_nonexecutable(self):
        self.stub("claude")
        self.assertIn("claude", self.run_helper("list").stdout)
        self.native.unlink()
        self.assertEqual(self.run_helper("run-claude").returncode, 1)
        self.stub("claude")
        self.native.chmod(0o644)
        self.assertNotIn("claude", self.run_helper("list").stdout)



    def test_status(self):
        self.assertEqual(self.run_helper("status", "--check").returncode, 0)
        self.assertTrue(json.loads(self.run_helper("status").stdout)["text"])
        self.stub("opencode")
        self.assertEqual(self.run_helper("status", "--check").returncode, 0)
        self.assertTrue(json.loads(self.run_helper("status").stdout)["text"])

    def test_json_escaping(self):
        self.stub("opencode")
        self.env["TRANSLATION"] = 'Agents "quoted"\nsecond line\\backslash'
        result = self.run_helper("status")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)["tooltip"], self.env["TRANSLATION"])






    def test_queries_never_use_mise(self):
        self.stub("claude")
        self.assertIn("claude", self.run_helper("list").stdout.splitlines())
        self.assertEqual(self.run_helper("menu").returncode, 0)
        self.assertIn("claude", (self.root / "log").read_text().splitlines())
        for args in [("list",), ("status",), ("menu",), ("launch", "claude")]:
            self.run_helper(*args)
        self.assertFalse((self.root / "mise-log").exists())


    def test_first_launch_install_and_path(self):
        template = self.root / "agent-template"
        template.write_text('#!/bin/sh\nprintf "%s" "$PATH" > "$LOG"\n')
        template.chmod(0o755)
        self.native.parent.mkdir(parents=True)
        for tool in ("mktemp", "bash", "rm"):
            (self.root / tool).symlink_to(shutil.which(tool))
        self.stub("curl", """[ "$1" = -fsSL ] && [ "$2" = https://claude.ai/install.sh ] && [ "$3" = -o ] || exit 2
echo '/usr/bin/cp "$HOME/agent-template" "$HOME/.local/bin/claude"' > "$4" """)
        legacy = self.root / "claude"
        legacy.write_text("#!/bin/sh\nexit 42\n")
        legacy.chmod(0o755)
        self.assertNotIn("claude", self.run_helper("list").stdout.splitlines())
        self.assertEqual(self.run_helper("run-claude").returncode, 0)
        self.assertEqual(legacy.read_text(), "#!/bin/sh\nexit 42\n")
        self.assertTrue((self.root / "log").read_text().startswith(str(self.native.parent) + ":"))
        self.stub("curl", "exit 99")
        self.assertEqual(self.run_helper("run-claude").returncode, 0)
        self.native.unlink()
        self.assertNotEqual(self.run_helper("run-claude").returncode, 0)
        self.stub("curl", """echo 'exit 8' > "$4" """)
        self.assertEqual(self.run_helper("run-claude").returncode, 8)
        self.stub("curl", """echo 'exit 0' > "$4" """)
        self.assertNotEqual(self.run_helper("run-claude").returncode, 0)
        self.env["FAKE_UID"] = "0"
        self.assertEqual(self.run_helper("run-claude").returncode, 1)

    def test_uninstalled_claude_can_be_selected(self):
        self.stub("curl")
        self.stub("bash")
        self.assertEqual(self.run_helper("menu").returncode, 0)
        self.assertIn("--selector\nprompt\nclaude\n", (self.root / "log").read_text())
        self.assertFalse((self.root / "mise-log").exists())
        self.assertEqual(self.run_helper("status", "--check").returncode, 0)


class Catalogs(unittest.TestCase):
    """A machine translation once lost the markers and the command words."""

    ROOT = HELPER.parents[1] / "share/argvus/i18n"

    def test_translations_keep_keys_markers_and_commands(self):
        source = json.loads((self.ROOT / "en-US/ai.json").read_text())
        # Only the AGENT placeholder may be translated inside the command line.
        before, after = source["usage"].split(": ", 1)[1].split("AGENT")
        for path in sorted(self.ROOT.glob("*/ai.json")):
            catalog = json.loads(path.read_text())
            self.assertEqual(catalog.keys(), source.keys(), path)
            for key, text in catalog.items():
                with self.subTest(catalog=path.parent.name, key=key):
                    self.assertEqual(
                        sorted(re.findall(r"\{\w+\}", text)),
                        sorted(re.findall(r"\{\w+\}", source[key])),
                    )
                    self.assertNotRegex(text, r"PH ?\d{2,}")
            with self.subTest(catalog=path.parent.name, key="usage"):
                self.assertIn(before, catalog["usage"])
                self.assertTrue(catalog["usage"].endswith(after), catalog["usage"])
            if path.parent.name != "en-US":
                for key in ("uninstall_title", "confirm_uninstall", "cancel"):
                    with self.subTest(catalog=path.parent.name, key=key):
                        self.assertNotEqual(catalog[key], source[key])


if __name__ == "__main__":
    unittest.main()
