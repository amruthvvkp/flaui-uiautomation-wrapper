# Changelog

Release notes are sourced live from [GitHub Releases](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases>) at documentation build time.

## [v1.0.0](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0>) — 2026-12-25

The first stable release of FlaUI for Python: the [FlaUI](<https://github.com/FlaUI/FlaUI>) 5.0 API for Windows UI automation, typed and Pythonic. It works with WinForms, WPF, Win32 and Store apps, through UIA2 or UIA3, with any Python test framework.

```
pip install flaui-uiautomation-wrapper
```

Requires Windows and 64-bit Python 3.11 to 3.15. The FlaUI DLLs are included.

### Upgrading

**This is not a drop-in upgrade from 0.x.** The library was rewritten, so module paths and many names have changed. The [upgrade guide](<https://pyflaui.dev/latest/upgrade-guide/>) lists the old and new names, and has a prompt you can give an AI agent to move a whole test suite. To stay on the old version, pin `flaui-uiautomation-wrapper<1`.

If you used a 1.0 beta, see [Changes since the 1.0 betas](<https://pyflaui.dev/latest/upgrade-guide/#changes-since-the-10-betas>).

### Highlights

- **FlaUI's public API in Python:** elements, all 34 UI Automation patterns, events, conditions, XPath, caching, screen capture and overlays. The [parity map](<https://pyflaui.dev/latest/parity/>) shows what is covered and what is not.
- **Typed throughout:** Pydantic models, Python enums and full type hints, so your editor can complete and check your code.
- **Pythonic:** snake\_case names, `with Automation(...)`, conditions combined with `&`, `|` and `~`, and `expect()` and retry helpers for waiting.
- **Clear errors:** .NET exceptions arrive as Python exceptions such as `ElementNotFound`.
- **Real-pixel coordinates** on scaled displays, for both UIA2 and UIA3.
- **Measured performance:** see the [benchmarks](<https://pyflaui.dev/latest/performance/>), including a comparison with pywinauto.
- **Ready for AI agents:** [skills for Claude Code and Codex](<https://pyflaui.dev/latest/ai-agents/>), and `llms.txt` for the docs.
- **New docs site:** [pyflaui.dev](<https://pyflaui.dev>), with a version picker and Python and C\# side by side.
- **MIT license.** Versions 0.1.x and the first 1.0.0 betas were LGPL-3.0-or-later.

### Known limitations

- WinForms combo boxes are unreliable because of a Windows/.NET bug ([\#75](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/issues/75>)).
- See [Troubleshooting](<https://pyflaui.dev/latest/troubleshooting/>) for other platform limitations.

### All changes since 0.1.1

#### Library

- feat: real-pixel coordinates, simpler Point and coordinate tips ([\#195](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/195>))
- fix: launch without waiting for a window, and WinForms tests on UIA3 alone ([\#194](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/194>))
- feat!: v1.0 API, types, exceptions, agent skills and versioned docs (GH-85) ([\#192](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/192>))
- fix: post\_wait, swallowed errors and wrong hints (GH-85) ([\#175](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/175>))
- feat(core): wrap FlaUI.Core.Debug details and XPath-to-element (GH-159) ([\#168](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/168>))
- feat(core): close small FlaUI.Core parity gaps (GH-161) ([\#167](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/167>))
- feat(core): port the missing FlaUI.Core.Definitions enums (GH-157) ([\#166](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/166>))
- feat(core): Pythonic condition combinators and true/false conditions (GH-158) ([\#165](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/165>))
- feat(capturing): typed capture/video settings and Python overlay classes (GH-160) ([\#164](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/164>))
- fix(core): derive GridRow and ListBoxItem from AutomationElement ([\#149](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/149>))
- Phase 0 stabilize + Phase 6 Pythonic integration (GH-87, GH-88) ([\#127](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/127>))
- feat(core): capturing/overlay/logging, exception translation, and unit-test coverage (GH-88, GH-73/95/103/96/68/87) ([\#126](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/126>))
- Core unit-test coverage (GH-88) + GitHub Pages docs workflow ([\#125](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/125>))
- feat(core): capturing, overlay, logging bridge + translate\_exceptions (GH-73/95/103/96/68/87) ([\#124](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/124>))
- feat(core): ScrollBars, tools, XPath navigator & event handlers (GH-99/100/105/94/77) ([\#123](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/123>))
- feat(patterns): remaining pattern families — completes all 34 patterns (GH-91) ([\#117](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/117>))
- feat(patterns): Text/Window/Transform/Dock pattern family (GH-91) ([\#116](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/116>))
- feat(patterns): Table/Scroll/Selection pattern family (GH-91) ([\#115](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/115>))
- feat(patterns): pattern-access architecture + first pattern family (GH-91) ([\#114](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/114>))
- feat(identifiers): add Python wrappers for FlaUI C\# identifiers (GH-98) ([\#113](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/113>))
- feat(exceptions): mirror FlaUI C\# exception hierarchy + identifier metadata (GH-102) ([\#112](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/112>))
- feat: add Python AutomationBase and UIA2/UIA3 automation facades ([\#108](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/108>))
- Add initial set of mappings from C\# to Python ([\#45](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/45>))

#### Performance and benchmarks

- feat(perf): benchmark AI-agent workloads (GH-85) ([\#172](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/172>))
- feat(perf): compare finds and actions with pywinauto (GH-85) ([\#169](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/169>))
- feat(perf): measure v1 success metrics, fix LGPL license files, switch to uv\_build (GH-85) ([\#150](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/150>))

#### Documentation

- docs: replace the pre-1.0 banner and fix README links on PyPI (GH-84) ([\#200](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/200>))
- docs: move the documentation to pyflaui.dev ([\#198](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/198>))
- docs: upgrade Zensical to 0.1.8, redirect old links, remove unused Pillow (GH-85) ([\#193](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/193>))
- docs(roadmap): mark Phase 0 complete and refresh Phase 8 status (GH-85) ([\#173](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/173>))
- docs: usage notes on element pages and a platform-limitations table (\#85) ([\#170](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/170>))
- docs(contributing): v1 code review audit of flaui/ (GH-85) ([\#163](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/163>))
- docs: Phase 7 — Python/C\# tabbed docs backed by runnable examples (GH-86) ([\#138](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/138>))
- docs: add "Running on CI/CD" guide for desktop UI automation ([\#132](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/132>))
- docs: polish landing page, consolidate nav, refresh theme ([\#129](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/129>))
- docs: reflect hybrid Azure Pipelines + AppVeyor CI in instruction files ([\#120](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/120>))
- docs: slim CLAUDE.md to durable reference, relocate tutorials to docs/ ([\#111](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/111>))
- docs: migrate documentation site from MkDocs Material to Zensical ([\#109](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/109>))
- feat: Add comprehensive MkDocs-based documentation site including API references, examples, and guides. ([\#106](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/106>))
- Update issue templates ([\#60](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/60>))

#### Packaging, licensing and releases

- chore(release): prepare for 1.0.0 and add an AI upgrade prompt ([\#197](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/197>))
- build(license): switch to MIT and add third-party notices ([\#191](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/191>))
- ci(release): start the PyPI upload of betas as its own run ([\#183](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/183>))
- ci(release): publish to PyPI with Trusted Publishing and attestations ([\#171](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/171>))
- build: support Python 3.11–3.15 and upgrade pythonnet to 3.2.1 (GH-136) ([\#137](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/137>))
- chore(v1): GitHub Actions PyPI publishing + v1.0.0 release prep ([\#135](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/135>))
- ci(release): stable-release draft workflow + live changelog docs page (GH-133) ([\#134](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/134>))
- chore: require Python \>=3.10,\\\<3.15 and pin pythonnet==3.1.0 ([\#110](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/110>))

#### Tests and CI

- ci: run only what a pull request's changes need ([\#199](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/199>))
- ci: give placeholder workflows no token permissions ([\#196](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/196>))
- test: stop faulthandler crashing the UI suite and skip AppVeyor tag builds ([\#189](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/189>))
- test(listbox): reset leftover selection before select\_by\_index (GH-83) ([\#156](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/156>))
- test(tree): wait for lazily realised tree items, drop GH-76 monitor ([\#155](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/155>))
- test(combobox): restore WPF ComboBox coverage, keep WinForms skip (GH-75) ([\#154](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/154>))
- test(integration): end-to-end journey suite across the UIA2/UIA3 x WinForms/WPF matrix (\#85) ([\#153](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/153>))
- build(lint): add pylint, bandit and vulture static analysis (GH-85) ([\#152](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/152>))
- ci: Python 3.11–3.15 + Windows image matrix, clean wheel-install smoke, install guide (GH-85) ([\#151](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/151>))
- fix(tests): dismiss leftover context menu breaking UIA2+WinForms setup (GH-82); GH-83 findings ([\#148](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/148>))
- fix(tests): resolve GH-80 and GH-74; investigate GH-82/83 ([\#131](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/131>))
- test(ui): normalize Phase 0 bug-backlog markers (GH-76/78/79/80/75/89) ([\#130](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/130>))
- test(patterns): UI integration tests for all pattern families + trim CI gate (GH-91) ([\#122](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/122>))
- ci: add hybrid Azure Pipelines and AppVeyor validation ([\#119](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/119>))
- Add initial unit tests ([\#70](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/70>))

[Compare 0.1.1 with 1.0.0](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.1.1...v1.0.0>) · [PyPI](<https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/>) · [Docs](<https://pyflaui.dev>)

---

## [v1.0.0b33](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b33>) — 2026-12-25 · pre-release

## Changelog

- docs: replace the pre-1.0 banner and fix README links on PyPI (GH-84) @amruthvvkp (\#200)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b32...v1.0.0b33>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0b33/
- 📚 **Docs:** https://pyflaui.dev/
- ⬇️ **Install:** `pip install flaui-uiautomation-wrapper==1.0.0b33`

---

## [v1.0.0b32](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b32>) — 2026-12-25 · pre-release

## Changelog

- ci: run only what a pull request's changes need @amruthvvkp (\#199)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b31...v1.0.0b32>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0b32/
- 📚 **Docs:** https://pyflaui.dev/
- ⬇️ **Install:** `pip install flaui-uiautomation-wrapper==1.0.0b32`

---

## [v1.0.0b31](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b31>) — 2026-12-25 · pre-release

## Changelog

- docs: move the documentation to pyflaui.dev @amruthvvkp (\#198)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b30...v1.0.0b31>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0b31/
- 📚 **Docs:** https://pyflaui.dev/
- ⬇️ **Install:** `pip install flaui-uiautomation-wrapper==1.0.0b31`

---

## [v1.0.0b30](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b30>) — 2026-12-25 · pre-release

## Changelog

- chore(release): prepare for 1.0.0 and add an AI upgrade prompt @amruthvvkp (\#197)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b29...v1.0.0b30>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0b30/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- ⬇️ **Install:** `pip install flaui-uiautomation-wrapper==1.0.0b30`

---

## [v1.0.0b29](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b29>) — 2026-12-25 · pre-release

## Changelog

- ci: give placeholder workflows no token permissions @amruthvvkp (\#196)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b28...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b28](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b28>) — 2026-12-25 · pre-release

## Changelog

- feat: real-pixel coordinates, simpler Point and coordinate tips @amruthvvkp (\#195)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b27...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b27](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b27>) — 2026-12-25 · pre-release

## Changelog

- build(license): switch to MIT and add third-party notices @amruthvvkp (\#191)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b26...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b26](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b26>) — 2026-12-25 · pre-release

## Changelog

- fix: launch without waiting for a window, and WinForms tests on UIA3 alone @amruthvvkp (\#194)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b25...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b25](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b25>) — 2026-12-25 · pre-release

## Changelog

- docs: upgrade Zensical to 0.1.8, redirect old links, remove unused Pillow (GH-85) @amruthvvkp (\#193)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b24...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b24](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b24>) — 2026-12-24 · pre-release

## Changelog

- feat!: v1.0 API, types, exceptions, agent skills and versioned docs (GH-85) @amruthvvkp (\#192)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b23...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b23](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b23>) — 2026-12-24 · pre-release

## Changelog

- test: stop faulthandler crashing the UI suite and skip AppVeyor tag builds @amruthvvkp (\#189)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b22...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b22](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b22>) — 2026-12-24 · pre-release

## Changelog

- ci(release): start the PyPI upload of betas as its own run @amruthvvkp (\#183)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b21...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b21](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b21>) — 2026-12-24 · pre-release

## Changelog

- ci(release): publish to PyPI with Trusted Publishing and attestations @amruthvvkp (\#171)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b20...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b20](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b20>) — 2026-12-24 · pre-release

## Changelog

- fix: post\_wait, swallowed errors and wrong hints (GH-85) @amruthvvkp (\#175)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b19...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b9](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b9>) — 2026-11-26 · pre-release

## Changelog

- test(combobox): restore WPF ComboBox coverage, keep WinForms skip (GH-75) @amruthvvkp (\#154)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b8...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b8](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b8>) — 2026-11-26 · pre-release

## Changelog

- test(integration): end-to-end journey suite across the UIA2/UIA3 x WinForms/WPF matrix (\#85) @amruthvvkp (\#153)
- build(lint): add pylint, bandit and vulture static analysis (GH-85) @amruthvvkp (\#152)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b7...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b7](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b7>) — 2026-11-26 · pre-release

## Changelog

- ci: Python 3.11–3.15 + Windows image matrix, clean wheel-install smoke, install guide (GH-85) @amruthvvkp (\#151)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b6...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b6](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b6>) — 2026-11-26 · pre-release

## Changelog

- feat(perf): measure v1 success metrics, fix LGPL license files, switch to uv\_build (GH-85) @amruthvvkp (\#150)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b4...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b5](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b5>) — 2026-11-26 · pre-release

## Changelog

- No changes

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b4...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b4](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b4>) — 2026-11-26 · pre-release

## Changelog

- fix(core): derive GridRow and ListBoxItem from AutomationElement @amruthvvkp (\#149)
- fix(tests): dismiss leftover context menu breaking UIA2+WinForms setup (GH-82); GH-83 findings @amruthvvkp (\#148)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b3...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b19](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b19>) — 2026-11-26 · pre-release

## Changelog

- feat(core): wrap FlaUI.Core.Debug details and XPath-to-element (GH-159) @amruthvvkp (\#168)
- feat(core): close small FlaUI.Core parity gaps (GH-161) @amruthvvkp (\#167)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b18...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b18](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b18>) — 2026-11-26 · pre-release

## Changelog

- feat(core): port the missing FlaUI.Core.Definitions enums (GH-157) @amruthvvkp (\#166)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b17...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b17](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b17>) — 2026-11-26 · pre-release

## Changelog

- feat(capturing): typed capture/video settings and Python overlay classes (GH-160) @amruthvvkp (\#164)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b16...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b16](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b16>) — 2026-11-26 · pre-release

## Changelog

- feat(core): Pythonic condition combinators and true/false conditions (GH-158) @amruthvvkp (\#165)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b15...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b15](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b15>) — 2026-11-26 · pre-release

## Changelog

- feat(perf): benchmark AI-agent workloads (GH-85) @amruthvvkp (\#172)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b14...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b14](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b14>) — 2026-11-26 · pre-release

## Changelog

- feat(perf): compare finds and actions with pywinauto (GH-85) @amruthvvkp (\#169)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b13...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b13](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b13>) — 2026-11-26 · pre-release

## Changelog

- docs(roadmap): mark Phase 0 complete and refresh Phase 8 status (GH-85) @amruthvvkp (\#173)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b12...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b12](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b12>) — 2026-11-26 · pre-release

## Changelog

- docs: usage notes on element pages and a platform-limitations table (\#85) @amruthvvkp (\#170)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b11...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b11](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b11>) — 2026-11-26 · pre-release

## Changelog

- docs(contributing): v1 code review audit of flaui/ (GH-85) @amruthvvkp (\#163)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b10...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b10](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b10>) — 2026-11-26 · pre-release

## Changelog

- test(listbox): reset leftover selection before select\_by\_index (GH-83) @amruthvvkp (\#156)
- test(tree): wait for lazily realised tree items, drop GH-76 monitor @amruthvvkp (\#155)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b9...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b3](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b3>) — 2026-11-25 · pre-release

## Changelog

- docs: Phase 7 — Python/C\# tabbed docs backed by runnable examples (GH-86) @amruthvvkp (\#138)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b2...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [v1.0.0b2](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b2>) — 2026-11-25 · pre-release

## Changelog

- build: support Python 3.11–3.15 and upgrade pythonnet to 3.2.1 (GH-136) @amruthvvkp (\#137)
- chore(v1): GitHub Actions PyPI publishing + v1.0.0 release prep @amruthvvkp (\#135)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/v1.0.0b1...v1.0.0b2>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0b2/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0b2`)

---

## [v1.0.0b1](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/v1.0.0b1>) — 2026-06-29 · pre-release

## Changelog

- ci(release): stable-release draft workflow + live changelog docs page (GH-133) @amruthvvkp (\#134)
- fix(tests): resolve GH-80 and GH-74; investigate GH-82/83 @amruthvvkp (\#131)
- test(ui): normalize Phase 0 bug-backlog markers (GH-76/78/79/80/75/89) @amruthvvkp (\#130)
- docs: add "Running on CI/CD" guide for desktop UI automation @amruthvvkp (\#132)
- docs: polish landing page, consolidate nav, refresh theme @amruthvvkp (\#129)
- Phase 0 stabilize + Phase 6 Pythonic integration (GH-87, GH-88) @amruthvvkp (\#127)
- feat(core): capturing/overlay/logging, exception translation, and unit-test coverage (GH-88, GH-73/95/103/96/68/87) @amruthvvkp (\#126)
- Core unit-test coverage (GH-88) + GitHub Pages docs workflow @amruthvvkp (\#125)

See details of [all code changes](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.1.1...v1.0.0>) since previous release

---

- 📦 **PyPI:** https://pypi.org/project/flaui-uiautomation-wrapper/1.0.0/
- 📚 **Docs:** https://amruthvvkp.github.io/flaui-uiautomation-wrapper/
- 🧪 Pre-releases are opt-in: `pip install --pre flaui-uiautomation-wrapper` (or pin `==1.0.0`)

---

## [0.1.1](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.1.1>) — 2023-10-13

### What's Changed

#### Exciting New Features 🎉

- Fix "ModuleNotFoundError: No module named 'config'" error. by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/59

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.1.0...0.1.1

---

## [0.1.0](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.1.0>) — 2023-09-24

### What's Changed

- Add Poetry for dependency management and PyPI publishing by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/35
- Amruthvvkp/issue32 Upgrade to FlaUI 4 and Pythonnet 3 by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/41
- Create CODE\_OF\_CONDUCT.md by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/55
- Prep minor release to support Python 3.8 and above versions by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/54

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.0.7...0.1.0

---

## [0.0.7](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.0.7>) — 2022-05-22

### What's Changed

- Patch setuptools to include binaries in package by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/30

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.0.6...0.0.7

---

## [0.0.6](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.0.6>) — 2022-05-22

### What's Changed

- Fixes Add VS Code task to publish releases \#26 by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/27

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.0.5...0.0.6

---

## [0.0.5](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.0.5>) — 2022-05-22

### What's Changed

- Add removed Python package build to package YAML by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/24

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.0.4...0.0.5

---

## [0.0.4](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.0.4>) — 2022-05-22

### What's Changed

- Minor update to packaging config to publish packages to PyPI by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/21

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.0.3...0.0.4

---

## [0.0.3](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.0.3>) — 2022-05-21

### What's Changed

- Amruthvvkp/issue11 by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/14
- ubuntuFix OS to Ubuntu on publish config by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/17

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.0.2...0.0.3

---

## [0.0.2](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.0.2>) — 2022-05-21

### What's Changed

- Fix setup.py to allow successful wheel builds for PyPI releases by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/12

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/compare/0.0.1...0.0.2

---

## [0.0.1](<https://github.com/amruthvvkp/flaui-uiautomation-wrapper/releases/tag/0.0.1>) — 2022-05-20

### What's Changed

- Amruthvvkp/issue2 - Create initial release for PyPI publishing by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/3
- Create python-package.yml by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/6
- Update OS from Ubuntu to Windows for Python GitHub Actions to test unit tests by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/9
- Create python-publish.yml by @amruthvvkp in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/10

### New Contributors

- @amruthvvkp made their first contribution in https://github.com/amruthvvkp/flaui-uiautomation-wrapper/pull/3

**Full Changelog**: https://github.com/amruthvvkp/flaui-uiautomation-wrapper/commits/0.0.1

---
