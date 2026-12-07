# tri-agent-kit

让三个 AI 角色在同一个文件夹里接力。用一份项目规格、一张三要素任务卡和一条交接记录，从定目标走到交文件。

## 10 秒空目录初始化 · Quick start

需要 Python 3.8 或更新版本。以下命令从已获取的套件根目录运行。  
Requires Python 3.8+. Run these commands from the kit directory.

```sh
kit="$PWD"
demo="$(mktemp -d)"
cd "$demo"
"$kit/tri-agent" --help
"$kit/tri-agent" init
"$kit/tri-agent" init
```

第一次输出五行 `created`，第二次输出五行 `kept`。其中四个文件位于隐藏目录 `.collab/`，团队岗位规则位于项目根目录。  
The first run creates five files. The second keeps existing files and preserves their contents.

```text
AGENTS.md
.collab/
  spec.md
  tasks.md
  dispatch-log.md
  handoff.md
```

| 命令 / Command | 用途 / What it does |
| --- | --- |
| `tri-agent init [dir]` | 初始化当前目录或指定目录 / Initialize the current or specified directory |
| `tri-agent task-card` | 输出空白任务卡，加 `--example` 查看月洞门示例 / Print a blank task card or add `--example` for the moon gate |
| `tri-agent doctor [dir]` | 扫描本地 UTF-8 文本中的常见敏感信息 / Scan local UTF-8 text for common sensitive patterns |

上表省略了示例中用来定位入口的 `"$kit/"`。从套件目录运行可用 `./tri-agent`，也可用 `python3` 加上入口文件路径。

## 三人怎么接力 · Team roles

| 岗位 / Role | 交给下一棒的内容 / Handoff |
| --- | --- |
| 项目总经理 / Project lead | 在 `.collab/spec.md` 定目标、范围和验收条件 / Define scope and acceptance criteria |
| 总工程师 / Lead engineer | 发一张写清目标、交付文件和验收条件的卡 / Write and review a three-part task card |
| 执行牛马 / Implementer | 按卡交文件，在 `.collab/handoff.md` 留下自查结果 / Deliver the file and record the self-check |

跟着 [完整搭建蓝图（BLUEPRINT.md）](BLUEPRINT.md)、[视频同款 4 张提示词卡 + 实战首轮需求模板](examples/video-prompt-cards.md) 和 [离线监控看板演示（dashboard.html，双击浏览器秒开）](dashboard.html) 就能零门槛让 AI 一步步搭出完整系统（含 `AGENTS.md` 范本、`.collab/` 总线契约、CLI/MCP 二级分包、独立审核打回门禁与 4 大高频避坑规则），也可以先看 [角色交接 XML 卡](examples/3-step-prompt-cards.md) 与填好的 [月洞门任务卡](examples/task-card.md)。仓库自带文本模板，制作示例镜头所需素材由使用者提供。

## 为什么轻薄本就能跑 · Runs on a regular laptop

CLI 只用 Python 标准库读写和扫描本地文件，无需安装第三方包、联网、模型账号或 GPU。角色使用的 AI 客户端可按需接入。  
The CLI uses only the Python standard library for local file operations. It runs offline with no third-party packages, model accounts, or GPU.

`doctor` 发现疑似问题时退出码为 1，目录无法读取等操作错误为 2。它报告命中文件和位置，发布前仍需人工复核。  
`doctor` returns 1 for findings and 2 for operational errors. Review files before publishing.

## 开源许可 · License

采用 MIT 许可证。使用、修改或分发时，请保留版权和许可声明。  
MIT licensed. Keep the copyright and license notice when redistributing copies or substantial portions.

[MIT 许可证全文 / Full MIT license](LICENSE)
