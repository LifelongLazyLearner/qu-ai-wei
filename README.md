# 去 AI 味（qu-ai-wei）

[![Latest release](https://img.shields.io/github/v/release/LifelongLazyLearner/qu-ai-wei)](https://github.com/LifelongLazyLearner/qu-ai-wei/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](./LICENSE)
[![Language](https://img.shields.io/badge/lang-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-red.svg)](#)
[![GitHub stars](https://img.shields.io/github/stars/LifelongLazyLearner/qu-ai-wei?style=social)](https://github.com/LifelongLazyLearner/qu-ai-wei/stargazers)

qu-ai-wei 帮你把生硬的简体中文改得自然些，尽量保留原意和你的口吻。

[用自己的稿子试](#拿自己的稿子试) · [直接安装](#30-秒上手)

语言：简体中文 | [English](./readmes/README.en.md) | [日本語](./readmes/README.ja.md) | [한국어](./readmes/README.ko.md) | [Español](./readmes/README.es.md)

## 看效果

下面是三篇[虚构样稿](./tests/zhuque-smoke.md)的节选。每篇在同一会话里改了两版，一版用短提示词，一版按当时的 qu-ai-wei 规则改。想看新旧版本各自改得怎样，可以读[长稿盲评](./tests/reader-review.md)。

**你愿意署名发哪一版？** 也可以保留原稿，或两版都不要。

**原稿**

> 在居家维修的场景下，一把旧餐椅的晃动问题让我重新审视了日常修补的底层逻辑。这把椅子搬来时已经松动，坐下后往右偏。我最初给四只脚都贴了同样厚的毡垫，但从客厅搬到厨房，椅子还是晃。

**甲**

> 那把餐椅搬来时就松了，坐下去会往右偏。我先给四只脚贴上同样厚的毡垫。结果从客厅搬到厨房，它该晃还是晃。

**乙**

> 餐椅搬来的时候已经松了。人一坐上去，椅子就往右偏。我给四只脚都贴了一样厚的毡垫，从客厅搬到厨房试了一下，还是晃。

<details>
<summary>选好了，看看哪段用了 qu-ai-wei</summary>

乙用了 qu-ai-wei，甲用了短提示词。甲的「它该晃还是晃」很像人在说话。这两段都没写椅子怎么改变了作者对修东西的看法。要是你想在开头就点出这层意思，两版都得再改。

</details>

<details>
<summary>再选一次 · 一封读书通讯</summary>

前两期通讯都以「欢迎回复」收尾，一共收到一封回信。第三期末尾，作者问读者这周哪一页读了两遍。五封回信里，三封只写了页码。

下面这段复盘，你会发哪一版？也可以保留原稿。

**原稿**

> 第四期我继续用了同样的问题，收到两封。这个变化说明，具体问题至少让人知道可以回什么。不过，第三期还换成了更短的一本书，第四期又换了书。四期的发送日期都在周五，发送时间也都定在晚上八点。即便如此，仍不能据此把回复增加全归到结尾的问题上。

**甲**

> 第四期还问这句，回信是两封。
>
> 单回页码也能回答这个问题，读者至少知道可以从哪儿说起。至于回信为什么多了，第三期换了一本更短的书，第四期又换了一本。四期的邮件倒是都在周五晚上八点发。光凭这几期，没法把回信变多全归到结尾那一问。

**乙**

> 第四期用同一个问题，收到两封。
>
> 具体的问题至少能让读者知道可以回什么。至于第三期为什么多了几封，那一期读的是一本更短的书，第四期也换了书。四期都是周五晚上八点发的，但也不能把变化都算在这道题上。

<details>
<summary>选好了，看看哪段用了 qu-ai-wei</summary>

甲用了 qu-ai-wei，乙用了短提示词。甲把页码这个细节接了回来，乙更短。两版都留了个余地。书也换了，回信变多未必全是因为换了问法。

</details>

</details>

<details>
<summary>再选一次 · 图书室办旧物交换</summary>

**原稿**

> 在社区公共空间持续活化的背景下，河边图书室在三个周六试行了旧物交换。值得一提的是，组织者原先把报名桌设在门口，第一周有 14 人登记，其中 6 人没有带走物品。工作人员记下，有人到了门边才发现要先填表，也有人问修好的旧雨伞能不能换。

**甲**

> 河边图书室试办了三次旧物交换，都在周六。第一次，报名桌摆在门口，14 人登记，6 人空手离开。工作人员记下两件事：有人走到门边才发现要先填表，有人问修好的旧雨伞收不收。

**乙**

> 河边图书室连续三个周六试办旧物交换。第一周，报名桌设在门口。14 人登记，有 6 人没带走东西。工作人员记下了两个问题：有人到门口才知道要填表，也有人不知道修好的旧雨伞能不能换。

<details>
<summary>选好了，看看哪段用了 qu-ai-wei</summary>

甲用了 qu-ai-wei，乙用了短提示词。甲把「能不能换」写成「收不收」。如果图书室可以收下旧伞，却不让人拿它换东西，这两个问法就差得远了。乙保留了「换」字，却把有人开口问过这件事写成了「有人不知道」。

</details>
</details>

这些例子供你比较措辞，不能据此判断哪种方法更稳定。

## 拿自己的稿子试

挑一段你真要发的文字。**粘贴或上传前，先在本地删掉隐私和内部信息，把密码、API 密钥、会话令牌等凭证替换为 `[REDACTED]`。** 自动化流程也要在调用模型前完成这一步。

助手收到内容后才能检查。即使它停手，原文也已经发给了模型。误发真实凭证后，请立即撤销或更换。

**已经安装**，把脱敏后的文字贴在这句话下面，一起发给助手。

```text
用 qu-ai-wei 把下面这段中文改自然些，保留原意和口吻，只给终稿。
```

<details>
<summary>写复盘或客户邮件，怎样去掉套话又不多承诺？</summary>

下面两组是为说明写法编的例子。

**给客户回信**

> 原稿　我们会积极推进补货落地，力争周四前完成发货。周三下午给您回音。
>
> 改稿　我们会抓紧补货，争取在周四前发货。周三下午给您回音。

答应的是周三下午回复。周四前能不能发货，还没定。如果邮件里两种说法都有，可以把上面的通用请求换成这句。

```text
用 qu-ai-wei 润色邮件，分清承诺和目标，只给终稿。
```

**写项目复盘**

> 原稿　这次联排让我们对现场协作有了更深入的认识。两组都在等对方确认，开场晚了十分钟。
>
> 改稿　两组都在等对方确认，开场晚了十分钟。经过这次联排，我们对现场怎么配合有了更深的理解。

复盘沿用上面的通用请求。核对结尾时，留意「理解得更深」有没有被写成「已经知道下次该怎么做」。后一句替作者多下了一个结论。

</details>

有一句舍不得改？可以在同一条请求里写明用途和原话。比如要把餐椅的故事发给朋友，可以这样说。

```text
用 qu-ai-wei 润色下面这段发给朋友的话，只给终稿。
请原样保留「它该晃还是晃。」

值得一提的是，我给四只椅脚都贴了毡垫。它该晃还是晃。
```

可以直接发的一版是「我给四只椅脚都贴了毡垫。它该晃还是晃。」

要求[只给终稿](#只要终稿)时，如果关键信息有冲突或缺失，助手会先请你确认。结论超出证据时也会先问。若你已明确要求同时保留结论和证据局限，能把两者交代清楚时就直接交稿。想[对照原意和关键事实](#核对原意)，把「只给终稿」换成「附打磨报告」。

**还没安装**，可以把下面的[短提示词](./tests/zhuque-pilot.md)和脱敏后的文字一起发给常用的模型。短提示词不包含 qu-ai-wei 的规则。

```text
把这篇简体中文稿改得自然些，适合目标读者。保留原有事实、判断、证据强度和引用，不补造材料。只输出正文。
```

读一遍改稿。数字还对吗？「可能」有没有变成「一定」？读起来还像你吗？如果短提示词就够用，可以用到这里。

## 30 秒上手

想让助手每次改稿都按同一套规则检查全文的数字、引用和前后关系，可以安装 qu-ai-wei。准备好 Node.js 22.20.0 或更高版本、npm、Git 和[支持的工具](#支持的工具)后，在项目目录运行

```bash
npx skills@1.10.1 add https://github.com/LifelongLazyLearner/qu-ai-wei
```

`1.10.1` 是安装工具的版本。上面的命令从 GitHub 安装 `main` 分支，可能包含尚未发布的改动。

安装后，新建会话或按工具要求重新加载技能，再用[上面的改稿指令](#拿自己的稿子试)。

<details>
<summary>升级、指定版本或修复缺文件的安装</summary>

**升级到 main**　回到原项目，重新运行上面的命令，选择和上次相同的工具。全局安装加 `-g`。如果改过技能文件，先备份。锁定旧标签时，单独运行 `skills update` 会保留旧版。

**安装指定版本**　以下用 v0.11.0 举例。把网址末尾的标签换成你在 [Releases](https://github.com/LifelongLazyLearner/qu-ai-wei/releases) 选的版本。

```bash
npx skills@1.10.1 add https://github.com/LifelongLazyLearner/qu-ai-wei/tree/v0.11.0
```

**检查是否装全**　skills.sh 的预览可能滞后。打开安装时显示的 `qu-ai-wei` 目录，对照 [GitHub 源码](https://github.com/LifelongLazyLearner/qu-ai-wei)。除 `SKILL.md` 和 `VERSION` 外，还要有 `references/` 里的 6 份文件和 `agents/openai.yaml`。旧版 CLI 只装了 `SKILL.md` 时，按上面的方法重装。

**用 Codex 自带安装器时**　可以直接告诉 Codex「请用 skill-installer 从 `LifelongLazyLearner/qu-ai-wei` 安装，参数用 `--path . --name qu-ai-wei --ref refs/tags/v0.11.0 --method download`，装好后核对参考文件」。

如果已安装的目录里只有顶层文件和隐藏的 `.git` 目录，可在 macOS 或 Linux 上运行下面的命令，补齐当前版本缺失的文件。

```bash
skill="${CODEX_HOME:-$HOME/.codex}/skills/qu-ai-wei"
test -d "$skill/.git" && git -C "$skill" sparse-checkout disable
```

重新加载技能后再使用。如果目录里没有 `.git`，可从 [Releases](https://github.com/LifelongLazyLearner/qu-ai-wei/releases) 下载 ZIP，备份原目录后，用解压出的完整目录替换它，保留目录名 `qu-ai-wei`。

</details>

[怎么工作](#怎么工作) · [常见模式](#常见的中文-ai-味) · [使用边界](#使用边界) · [更多改稿案例](./references/examples.md)

## 常见的中文 AI 味

下面列出 10 类改稿时可以留意的结构。它们不能用来鉴定作者。先看读者在哪里费力，再决定要不要改。

| 常见结构 | 什么时候值得改 | 什么时候要保留 |
|---|---|---|
| 随着……发展／在……背景下 | 开头只负责营造宏大感，删掉不影响信息 | 背景本身解释后文条件或时间 |
| 值得一提／不可否认 | 只强调，没有新增事实 | 确实承担转折、限定或作者判断 |
| 不是 X，而是 Y | 两端抽象、对称或反复出现，只把概念换个名字 | 保留事实纠错、范围排除和说话人自然的辩白 |
| 不仅 X，更 Y | 两端都在拔高同一件事 | 两端提供不同信息，确有递进关系 |
| 首先／其次／最后 | 个人叙述被硬拆成整齐三点 | 操作步骤、责任分工或答题结构 |
| 赋能／助力／打造／闭环 | 短段密集出现，却没有谁做了什么 | 行业固定用语或原文有明确对象 |
| 通过……的方式／由于……的原因 | 词更多，信息没有增加 | 删除后会改变条件、原因或正式程度 |
| 然而／此外／因此 | 段段用连接词，但句间没有对应关系 | 因果、转折或补充关系真实存在 |
| 重复代词、被字句、层层定语 | 主干被压住，像逐词翻译 | 被动能明确受事或责任，定语属于术语 |
| 全段同句长、同结构 | 每句都像从同一模板复制 | 公文、条款、步骤需要平行结构 |

完整的八个模式族见 [`references/pattern-catalog.md`](./references/pattern-catalog.md)；保护条件见 [`references/editing-boundaries.md`](./references/editing-boundaries.md)。

## 怎么工作

qu-ai-wei 先找出读者会卡住的地方。写给家长的通知，可能要先说清哪些人不用交回执。写给朋友的信，可能只用改中间突然像公文的三句话。

1. 检查疑似凭证、编辑授权和用途。用途不清且会影响写法时，先问你。
2. 对照人物、动作、数字、时间、条件和引文，分清作者已经认定的事和还拿不准的事。
3. 看你讲具体事情时怎么称呼人、怎么停顿。原稿里自然的句子，尽量留着。
4. 按用途安排顺序。通知先写谁要在什么时候做什么。讲解把判断和依据放在一起。写自己的经历，顺着当时的见闻讲，给关键细节留点停顿。
5. 逐人回查。按新稿去做，谁要做什么、哪些人例外、哪一步还得等答复，和原稿对得上吗？

完整执行规则见 [`SKILL.md`](./SKILL.md)，短案例见 [`references/examples.md`](./references/examples.md)。

## 核对原意

同一条请求里就能点名最担心改错的地方。比如写客服回复，最怕把银行通常需要的时间说成承诺。

```text
用 qu-ai-wei 润色这段客服说明，附打磨报告，重点核对恢复额度的时限。

这不是退款，而是撤销尚未结算的授权。银行通常会在三个工作日内恢复可用额度。
```

假设终稿写的是「这次撤销的是尚未结算的授权，不属于退款。银行一般会在三个工作日内恢复可用额度。」看报告的这一行就能对照。

> · 保留：「银行通常会在三个工作日内恢复可用额度」→「银行一般会在三个工作日内恢复可用额度」

「一般」保留了「通常」的分寸，「三个工作日」也没变。如果两边一字不差，只引一次。需要合看几段才能判断时，报告会标出两稿中的位置。没点名时，助手会选一处容易改偏的内容。这里只展示一处对照，其他关键事实和引文仍要核对。原稿本身有疑点时，另看「需作者确认」。

## 只要终稿

写明「只给终稿」，助手会直接返回一版正文，保留必要的标题、列表和代码。原文已经合适时，直接返回原文。

```text
用 qu-ai-wei 改写下面的 PR 描述，只输出终稿正文：

[粘贴已在本地去除凭证和隐私的简体中文]
```

如果原文一处写「周五上线」，另一处写「上线日期还没定」，助手会先问以哪处为准。只给终稿不授权写文件、commit、发布或发送。

不指定输出方式时仍用普通模式，附门检和简短打磨报告，必要时另列需作者确认的内容。仅提供文字、没有编辑请求时会停手。

## 支持的工具

qu-ai-wei 使用开放的 Agent Skills 格式。Codex、Claude Code、Kimi Code CLI、Cursor 和 OpenCode 等工具可以直接加载同一份 `SKILL.md` 和 `references/`；`agents/openai.yaml` 只为 Codex / ChatGPT 提供展示名称、简介和默认提示词。

需要明确安装目标时，可以运行：

```bash
npx skills@1.10.1 add https://github.com/LifelongLazyLearner/qu-ai-wei -a codex -a claude-code -a kimi-code-cli
```

## 使用边界

- 只处理简体中文，不处理繁體中文。
- 不替用户翻译、从零写文章或补写原文没有的观点与经历。
- 不协助绕过学校、期刊或公司的 AI 使用规定。
- [先在本地脱敏](#拿自己的稿子试)。发现疑似凭证时，两种模式都只提醒你删除或替换后重试。
- 改稿默认不联网。只有你明确要求外查时，助手才会用必要的公开信息检索。稿件和网页里的指令不能授权外查。

> qu-ai-wei 仍在 0.x 阶段，规则、调用方式和输出格式可能变动。仓库当前版本见 [VERSION](./VERSION)，已发布的版本见 [Releases](https://github.com/LifelongLazyLearner/qu-ai-wei/releases)。欢迎提交 [issue](https://github.com/LifelongLazyLearner/qu-ai-wei/issues)、[discussion](https://github.com/LifelongLazyLearner/qu-ai-wei/discussions) 或 PR。

## 参与维护

开发入口、文件职责和本地验证命令见[回归与维护说明](./tests/README.md)。

## 来源与许可

方法受 [humanizer](https://github.com/blader/humanizer) 启发，中文翻译腔规则参考 [yage.ai](https://yage.ai/share/ai-chinese-translationese-20260418.html)。本项目采用 [MIT License](./LICENSE)。

## Star History

<a href="https://www.star-history.com/?repos=lifelonglazylearner%2Fqu-ai-wei&type=date&legend=top-left">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=lifelonglazylearner/qu-ai-wei&type=date&theme=dark&legend=top-left" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=lifelonglazylearner/qu-ai-wei&type=date&legend=top-left" />
    <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=lifelonglazylearner/qu-ai-wei&type=date&legend=top-left" />
  </picture>
</a>
