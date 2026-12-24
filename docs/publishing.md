# PDF2Word CN 发布手册

## 可复制的上架文案

**中文名称**　中文讲义 PDF 转 Word

**英文名称**　PDF to Word for Chinese Worksheets

**短介绍**　把文字型试卷、讲义和学习单转成可编辑的 Word。还原表格、填空线和着重号，可逐页对照原稿。

**详细介绍**　想在旧试卷上换道题，或给学习单多加一行表格？选择一份能选中文字的单栏 PDF，生成原生 Word 段落和表格。保留下划线填空、字下着重号和页码域。安装 LibreOffice 后可查看原件和结果的逐页对照，发现分页变化。脚本在当前运行环境中处理文件，无需在线转换 API。需要 Python 和转换依赖。扫描页须先 OCR，复杂公式、分栏和缺少字体的文档可能需要手动调整。

**English listing**　Turn text-based Chinese worksheets, handouts and exams into editable DOCX files. Edit native paragraphs and tables, fill in underlined blanks and inspect page breaks. Optional LibreOffice previews place the original and converted pages side by side. Requires local Python and the conversion engine. Scans need OCR first. No conversion API key required.

**分类**　办公效率 / 教育 / 文档处理 · Productivity / Education

**关键词**　PDF 转 Word、试卷还原、讲义、学习单、可编辑表格、填空线、DOCX、PDF to Word、Chinese worksheets

**代码**　[starCarlos/pdf2word-cn](https://github.com/starCarlos/pdf2word-cn) · [Skill 子目录](../skills/pdf2word-cn) · [图标](../.claude-plugin/icon.png) · [首屏对照图](images/compare.png)

**示范请求**

- 把这份学习单转成 Word，保留能打字的填空线和能加行的表格。
- 这份讲义有两页，帮我转换并检查有没有跑到第三页，指出必须手工处理的地方。
- Convert this Chinese worksheet to DOCX and check the table, fill-in blanks and page count.

**示范结果**　两页合成学习单生成一张 3×3 原生表格、三处下划线填空、九个带着重号的字。LibreOffice 回渲两页。预览器可能隐藏着重号，页码装饰与字体也可能变化。数字只对应随附演示。

## 生成与检查

在代码仓库根目录运行。压缩包按白名单生成，不包含本地环境、测试文档、缓存或用户文件。只在发版时更新版本号，确保 SKILL.md 和插件清单一致。更新引擎需同步检查 scripts/requirements.txt 中的仓库提交和 SHA-256。

```sh
python3 tools/package_skill.py
gh skill publish --dry-run
claude plugin validate .
```

产物位于 `dist/pdf2word-cn-1.0.0/`，每次打包后用 SHA256SUMS 核对。不要上传整个仓库或整个 dist 文件夹。

| 文件 | 用途 |
|---|---|
| pdf2word-cn-standard.zip | 解压根层直接是 SKILL.md，适合要求根文件的入口 |
| pdf2word-cn-folder.zip | 最外层为 pdf2word-cn 文件夹，适合按目录安装 |
| pdf2word-cn-workbuddy.zip | WorkBuddy 的目录版，增加双语名称、简介、示例、版本和作者 |
| SHA256SUMS | 以上三个包的 SHA-256 |
| demo.zip | 单独提供的演示附件。含合成原件、DOCX、两页对照图，不作为技能包上传 |

重新做演示时，在已装项目测试依赖及 LibreOffice 的环境运行 `python3 tools/demo_skill.py`。演示不需要真实文档。只展示合成件，不要附调试日志或原始文件路径。使用云端运行环境前核实是否允许接收文档、执行 Python 和安装依赖。只接受纯文本提示的环境不能独立运行此工具。

## 按渠道提交

**先检查公开版本。** 以下 GitHub 入口只有在包含技能目录的版本已推送后才生效。用未登录浏览器查看 [SKILL.md](https://github.com/starCarlos/pdf2word-cn/blob/main/skills/pdf2word-cn/SKILL.md) 和 [插件清单](https://github.com/starCarlos/pdf2word-cn/blob/main/.claude-plugin/plugin.json)。先搜名称和作者，避免交叉收录后重复提交。网页字段与许可按实际提交页复核。

| 渠道 | 操作与限制 |
|---|---|
| [skills.sh](https://www.skills.sh/docs/faq) | 公开仓库后运行 `npx skills add starCarlos/pdf2word-cn --list` 验证识别。README 中提供单项安装命令。榜单依赖真实用户的安装统计。 |
| [腾讯 SkillHub](https://www.skillhub.cn/) | 个人入口需实名和审核。按当前页面要求选技能目录或对应层级的 ZIP，预览时确认脚本和 requirements.txt 都在。未确认当前表单的 ZIP 层级。 |
| [Skills Directory](https://app.skillsdirectory.com/submit) | 登录后提交仓库或具体 Skill 地址，按表单要求选用，优先使用英文标题和示例。 |
| [LobeHub](https://lobehub.com/docs/usage/community/become-a-creator) | Skills → Submit Repository，选择公开仓库。若客户端不支持本地 Python，注明仅可下载到兼容环境使用。 |
| [SkillsMP](https://skillsmp.com/) | 公开后搜索仓库确认索引。没有保证收录时间。 |
| [Claude 插件目录](https://claude.com/docs/plugins/submit) | 用有权限的付费账户在[开发者入口](https://claude.ai/directory/manage)选择 Plugin bundle，指定仓库根目录。门户 Validate 后再提交审核，插件与 Skill 选一种安装。 |
| [WorkBuddy](https://open.workbuddy.cn/docs/skill) | 先看 SkillHub 分类是否已有同一版本。独立上架需开发者资质，核对专版作者 starCarlos 与入驻主体是否一致。 |
| [ClawHub](https://docs.openclaw.ai/clawhub/skill-format) | **暂缓。** 强制 MIT-0，当前封装与引擎均按 MIT 准备。需权利人确认封装可另授 MIT-0，再生成许可匹配的独立版本。不要直接提交当前包。 |
| [Claude Code Templates](https://github.com/davila7/claude-code-templates#contributing) | 依维护方贡献规范单独开 PR。先确认外部 Python 依赖可接受。 |
| [TRAE 轻量版](https://docs.coze.cn/guides_skill_faq) | 先在其环境部署并跑合成样例，再提交封面和案例。更新需重新审核。 |
| [Skillstore](https://skillstore.io/docs/faq) | 提交 GitHub 地址并等待自动检查。 |
| [SkillHub.club](https://www.skillhub.club/app/skills) | 支持 ZIP，上传后确认 scripts 随包保留。单传 SKILL.md 缺转换入口。 |

## 核对效果

记录上架日期和可搜索日期。第 7 天、第 14 天分别查看站内安装、下载、[GitHub 来源访问](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)和反馈。无数据记为未知。反馈优先征集操作系统、文档类型、页数变化和可复现的合成例子，不索取带个人信息的试卷。
