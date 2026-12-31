# 去 AI 味（qu-ai-wei）

qu-ai-wei 是装在 Claude Code、Codex 等 AI 助手里的简体中文改稿技能。把写好的邮件、通知或文章交给助手，它会帮你删掉套话、理顺段落，尽量保留你的原意和说话习惯。

语言：简体中文 | [English](./readmes/README.en.md) | [日本語](./readmes/README.ja.md) | [한국어](./readmes/README.ko.md) | [Español](./readmes/README.es.md)

## 客户催发货，怎么回信？

客户问什么时候能发货。你还没法确定发货日期，但可以答应周三下午给他回信。

**原稿**

> 我们会积极推进补货落地，力争周四前完成发货。周三下午给您回音。

**改稿示例**

> 我们会抓紧补货，争取在周四前发货。周三下午给您回音。

「积极推进补货落地」说成「抓紧补货」就够了。「争取」得留着，删了就等于答应客户周四前发货。最后一句已经很清楚，原样保留。

[安装](#安装) · [试改一段](#试改一段) · [比较两种改法](#看效果)

## 安装

如果你用的是 Claude Code、Codex、Kimi Code CLI、Cursor 或 OpenCode，可以按下面的步骤安装。其他助手需要支持 Agent Skills 格式。

先准备好 Node.js 22.20.0 或更高版本、npm 和 Git。在项目目录打开终端，运行下面的命令，按提示选择你用的助手。

```bash
npx skills@1.10.1 add https://github.com/LifelongLazyLearner/qu-ai-wei
```

安装后新建会话，或按助手的提示重新加载技能。`1.10.1` 是安装工具的版本。命令默认从 `main` 分支安装，可能包含尚未发布的改动。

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

## 试改一段

**换成自己的稿子前，先在本地删掉隐私和内部信息，把密码、API 密钥、会话令牌等替换为 `[REDACTED]`。** 自动化流程也要在调用模型前完成这一步。助手发现疑似凭证时会停下，但这时原文已经发给了模型。误发真实凭证后，请立即撤销或更换。

把下面整段发给装好技能的助手，就能试改开头那封邮件。

```text
用 qu-ai-wei 把下面这段中文改自然些，保留原意和口吻，只给终稿。

我们会积极推进补货落地，力争周四前完成发货。周三下午给您回音。
```

助手会直接给你一版正文。措辞可能和上面的示例不同。读一遍，看看客户能否分清哪天会收到回信、哪天有望发货。

第二次用去 AI 味时，你保留了哪处修改，又撤回了哪处？欢迎在 [GitHub Issues](https://github.com/LifelongLazyLearner/qu-ai-wei/issues) 里说说原因。留言是公开的，请别贴原稿或个人信息。

## 怎么让助手按你的意思改

- **只想润色几句**，可以说「只改第二段，其他地方原样保留」。
- **想保留自己的口吻**，可以说「这是回老客户的，请原样保留『周三下午给您回音。』」。
- **想调整长文顺序**，可以说「重写这篇复盘，把每个结论和支持它的数据放在一起，保留原来的小标题」。

## 核对原意

想看改了哪里，把「只给终稿」换成「附打磨报告，重点核对发货时间」。报告会简述结构和措辞的变化，并摘出一处原文和改稿供你核对。拿开头的邮件举例，你可以这样对照两稿。

> 原稿写的是「力争周四前完成发货」，改后是「争取在周四前发货」。两种说法都给发货时间留了余地。

<details>
<summary>再看一个例子，怎样核对客服回复里的时间？</summary>

同一条请求里就能点名最担心改错的地方。比如写客服回复，最怕把银行通常需要的时间说成承诺。

```text
用 qu-ai-wei 润色这段客服说明，附打磨报告，重点核对恢复额度的时限。

这不是退款，而是撤销尚未结算的授权。银行通常会在三个工作日内恢复可用额度。
```

假设终稿写的是「这次撤销的是尚未结算的授权，不属于退款。银行一般会在三个工作日内恢复可用额度。」看报告的这一行就能对照。

> · 保留：「银行通常会在三个工作日内恢复可用额度」→「银行一般会在三个工作日内恢复可用额度」

「一般」保留了「通常」的分寸，「三个工作日」也没变。如果两边一字不差，只引一次。需要合看几段才能判断时，报告会标出两稿中的位置。没点名时，助手会选一处容易改偏的内容。这里只展示一处对照，其他关键事实和引文仍要核对。原稿本身有疑点时，另看「需作者确认」。

</details>

## 只要终稿

在请求中写明「只给终稿」，助手就会省去报告，保留正文所需的标题、列表和代码。原文已经合适时，会直接返回原文。

默认回复包含编辑判断、终稿和简短报告。原稿有疑点时，助手会列出需要你确认的地方。即使要求只给终稿，遇到「周五上线」和「上线日期还没定」这样的矛盾，它也会先问清楚。

## 适用范围

- 目前只改已有的简体中文稿件。翻译、繁体中文改稿和从零写作都超出了这个技能的范围。
- 改稿时会核对数字、条件、引文和判断的语气。默认不联网查证，只有你明确要求外查时才会检索必要的公开信息。发送或发布前，请自己再核对关键事实。
- 「AI 味」指读起来生硬、空泛或重复的表达。单凭这些特征无法判断谁写了文章。本技能不协助规避学校、期刊或公司的 AI 使用规定。

[更多改稿示例](./references/examples.md) · [常见写法](./references/pattern-catalog.md) · [哪些内容要保留](./references/editing-boundaries.md) · [完整规则](./SKILL.md)

## 看效果

同一篇稿子，用一条[简短的改稿提示词](./tests/zhuque-pilot.md)和用这套规则改，读起来有什么差别？

<details>
<summary>比较三篇虚构样稿的两种改法</summary>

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

</details>

## 反馈与维护

项目仍在 0.x 阶段，规则和输出格式可能变化。查看[当前版本](./VERSION)或[已发布版本](https://github.com/LifelongLazyLearner/qu-ai-wei/releases)。

如果助手改偏了意思，欢迎在 [Issues](https://github.com/LifelongLazyLearner/qu-ai-wei/issues) 里贴出脱敏后的原句、改稿和你想保留的意思。提交 PR 前可参考[本地验证说明](./tests/README.md)。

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
