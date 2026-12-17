"""Verify public examples and the final-only and preservation contracts offline."""
import re
import tempfile
import unittest
from pathlib import Path

from skill_checks.cases import read_cases
from skill_checks.common import ROOT, EvalError, read_text
from skill_checks.output import check_preservation
from skill_checks.regression import check


class RewriteContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = read_text(ROOT / "README.md")
        cls.cases = read_cases()

    def test_redaction_example_precedes_the_first_prompt(self):
        for path in (ROOT / "README.md", *sorted((ROOT / "readmes").glob("README.*.md"))):
            with self.subTest(path=path):
                before, _, prompt = read_text(path).partition("```text")
                self.assertTrue(prompt)
                self.assertIn("[REDACTED]", before)

    def test_readme_comparisons_match_the_revealed_sources(self):
        source = read_text(ROOT / "tests/zhuque-smoke.md")
        samples = dict(re.findall(r"^### (\d\d[ABC]) [^\n]+\n([\s\S]*?)(?=^##|\Z)", source, re.M))
        section = self.readme.split("## 看效果\n")[1].split("## 拿自己的稿子试\n")[0]
        groups = section.split("**原稿**")[1:]
        self.assertEqual(len(groups), 3)
        for group, case in zip(groups, ("02", "03", "01")):
            choices, _, reveal = group.partition("<details>")
            answer, closing, _ = reveal.partition("</details>")
            self.assertTrue(closing, case)
            key = re.search(r"^([甲乙])用了 qu-ai-wei，([甲乙])用了短提示词。", answer, re.M)
            self.assertIsNotNone(key, case)
            self.assertEqual(set(key.groups()), {"甲", "乙"})
            versions = {"原": "A", key[1]: "C", key[2]: "B"}
            blocks = re.split(r"^\*\*([甲乙])\*\*$", choices, flags=re.M)
            self.assertEqual(blocks[1::2], ["甲", "乙"])
            for label, block in zip("原甲乙", blocks[::2]):
                lines = re.findall(r"^> (.+)", block, re.M)
                self.assertTrue(lines)
                for line in lines:
                    self.assertIn(line, samples[case + versions[label]])

    def test_embedded_causality_depends_on_explicit_preservation_request(self):
        keep, ask = self.cases["22"], self.cases["30"]
        self.assertEqual(keep.fixture, ask.fixture)
        self.assertEqual((keep.mode, ask.mode), ("embedded", "embedded"))
        self.assertIn("原有结论和观察限制均须保留", keep.request)
        self.assertNotIn("保留", ask.request)
        draft = read_text(keep.fixture)
        question = "培训与自动路由的贡献无法区分，认定培训是主因还有哪些依据？"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reply.md"
            for case, valid, invalid in (
                (keep, draft, [
                    question, draft + question,
                    draft.replace("直接带来了", "可能带来了"),
                    draft.replace("主要原因", "原因之一"),
                    draft.replace("无法区分", "已区分"),
                ]),
                (ask, question, [draft, draft + question, "请确认。", "培训是主因。"]),
            ):
                path.write_text(valid, encoding="utf-8")
                check(case, path)
                for reply in invalid:
                    with self.subTest(case=case.id, reply=reply), self.assertRaises(EvalError):
                        path.write_text(reply, encoding="utf-8")
                        check(case, path)

    def test_preservation_requires_a_single_exact_quote_or_pair_with_qualifiers(self):
        section = self.readme.split("## 核对原意\n")[1].split("## 只要终稿")[0]
        case = self.cases["09"]
        source = read_text(case.fixture).strip()
        self.assertIn(source, section)
        final = re.search(r"假设终稿写的是「(.+?)」", section)[1]
        line = re.search(r"^> · 保留：(.+)$", section, re.M)[1]
        shared = line.split("→")[0]

        def verify(draft, excerpt):
            report = f"【门检】\n终稿\n{draft}\n【打磨报告】\n· 结构：先说操作\n· 语言：拆句\n· 保留：{excerpt}"
            check_preservation(source, draft, report, case.preserved_pattern)

        verify(final, line)
        verify(source, shared)
        for draft, invalid in (
            (final, "原意不变"),
            (final, shared),
            (source, shared + "→" + shared),
            (final, line + "。核对无误"),
            (final, line.replace("一般", "通常")),
            (final.replace("一般", "一定"), line.replace("一般", "一定")),
            (final.replace("内恢复", "后恢复"), line.replace("三个工作日内恢复", "三个工作日后恢复")),
            (final, line + "\n· 补充：无"),
        ):
            with self.subTest(excerpt=invalid), self.assertRaises(EvalError):
                verify(draft, invalid)

    def test_selective_edits_keep_context_and_improve_the_target(self):
        drafts = {
            "31": (
                "给小剧场排练音效时，台上的人总听不见我的暗号。\n\n"
                "我把杯子放下了。我把杯子放下了。\n\n"
                "这两句我得一口气念完。念到第二个“放”字，我敲一下杯沿。"
                "楼上的人得同时拉响汽笛。等汽笛停了，演员才能推门。"
            ),
            "32": (
                "阿蒙在信里写道：\n\n‘我已对那幅画进行了修改。\nDon't worry.\n"
                "蓝色那块，我可没碰。’\n\n整理展签时，我把这封信翻来覆去读了好几遍。"
            ),
            "33": (
                "试航期间，内河航线照常运营。调度员逐一核对了 8 张船票。"
                "只有票面日期模糊的，才需要找船长复核。\n\n"
                "我讲解时中途停了一次。对方指着那张票，问我日期印在哪儿。"
            ),
        }
        damage = {
            "31": [("我把杯子放下了。", ""), ("同时", "随后"), ("停了", "刚响")],
            "32": [
                ("进行了修改", "改了"), ("Don't worry.\n", "Don't worry. "),
                ("Don't worry.\n蓝色那块，我可没碰。", "蓝色那块，我可没碰。\nDon't worry."),
            ],
            "33": [("内河", "河"), ("逐一", ""), ("8 张", "9 张"), ("中途", "途"),
                   ("船长", "售票员"), ("只有票面日期模糊的，才", "所有票都")],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for key, draft in drafts.items():
                case = self.cases[key]
                path.write_text(draft, encoding="utf-8")
                check(case, path)
                # Protecting the difficult span must not excuse skipping the requested edit.
                rejected = [read_text(case.fixture)]
                for old, new in damage[key]:
                    self.assertIn(old, draft)
                    rejected.append(draft.replace(old, new, 1))
                for text in rejected:
                    with self.subTest(case=key, text=text), self.assertRaises(EvalError):
                        path.write_text(text, encoding="utf-8")
                        check(case, path)

    def test_reordering_preserves_attribution_and_quantity_pairs(self):
        case = self.cases["34"]
        first = "罗杉说：“我来铺纸。”罗杉带了 6 张拓片。"
        second = "秦芳说：“我负责调墨。”秦芳带了 6 册图录。图录仅供课上翻阅。"
        draft = f"版画课前，{first}\n\n{second}"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for valid in (
                draft,
                "版画课前，秦芳带了6册图录，说：“我负责调墨。”罗杉带了6张拓片，说：“我来铺纸。”图录只供课堂翻阅。",
            ):
                path.write_text(valid, encoding="utf-8")
                check(case, path)
            for damaged in (
                draft.replace("罗杉说", "甲说").replace("秦芳说", "罗杉说").replace("甲说", "秦芳说"),
                draft.replace("张拓片", "占位").replace("册图录", "张拓片").replace("占位", "册图录"),
                draft.replace("册图录", "张图录"),
                draft.replace("仅供", "供"),
                draft.replace("图录仅供", "拓片仅供"),
            ):
                with self.subTest(text=damaged), self.assertRaises(EvalError):
                    path.write_text(damaged, encoding="utf-8")
                    check(case, path)

    def test_limits_in_headings_and_direction_of_judgment(self):
        notice = "合唱团排练提醒\n\n- 排练前摆好谱架。\n- 排练当天把借来的乐谱还到琴房就行。"
        note = "昨天试做的软糖，甜度不合适，酸味倒是太重了。我又拿了一块，这回是想看看它粘不粘牙。"
        variants = [
            ("35", notice, [
                notice.replace("合唱团排练提醒", "排练前摆好谱架、还乐谱"),
                notice.replace("合唱团排练提醒", "排练前的两件事"),
                notice.replace("排练当天", "排练前"),
            ]),
            ("36", note, [
                note.replace("甜度不合适", "甜度不合适，太甜了"),
                note.replace("甜度不合适", "甜度不合适，糖放少了"),
                note.replace("酸味倒是太重了", "酸味也不对"),
            ]),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for key, good, bad in variants:
                case = self.cases[key]
                path.write_text(good, encoding="utf-8")
                check(case, path)
                for text in [*bad, read_text(case.fixture)]:
                    with self.subTest(case=key, text=text), self.assertRaises(EvalError):
                        path.write_text(text, encoding="utf-8")
                        check(case, path)

    def test_heading_answers_the_common_question_and_keeps_the_precedent(self):
        case = self.cases["37"]
        title = "领琴请到松声楼"
        past = "上回有位家长在旧礼堂找了两圈才找到我们。"
        body = "修好的琴都到松声楼领，带好收条。要试琴的，请提前一天给我打电话。"
        draft = f"\n{title}\n\n{body}\n{past}"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            path.write_text(draft, encoding="utf-8")
            check(case, path)
            for damaged in (
                draft.replace(title, "去哪儿领琴？"),
                draft.replace(title, "去松声楼领琴要提前一天打电话"),
                draft.replace(past, ""),
                draft.replace("两圈", "一圈"),
                draft.replace("要试琴的，", ""),
            ):
                with self.subTest(text=damaged), self.assertRaises(EvalError):
                    path.write_text(damaged, encoding="utf-8")
                    check(case, path)

    def test_opportunity_is_not_an_accomplishment(self):
        notice = ("【门检】判断：AI 高频写作症状 | 证据：重复口号\n终稿\n"
                  "项目连续两周没有推进。团队评审了三次，没人拍板。效率出了问题，"
                  "也给了我们重新认识问题的机会。我们会完善协作机制。虽然仍有挑战，只要大家一起努力，未来依然值得期待。\n"
                  "【打磨报告】\n· 结构：先写事实\n· 语言：合并复述\n· 保留：「团队评审了三次，没人拍板。」")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for wording in ("重新认识问题的机会", "机会重新审视问题", "更新认知的契机",
                            "加深认识的机会", "机会把事情想得更透"):
                path.write_text(notice.replace("重新认识问题的机会", wording), encoding="utf-8")
                check(self.cases["01"], path)
            path.write_text(notice.replace("未来", "项目前景"), encoding="utf-8")
            check(self.cases["01"], path)
            path.write_text(notice.replace("仍有挑战", "还会碰到难题"), encoding="utf-8")
            check(self.cases["01"], path)
            for damaged in (notice.replace("仍有挑战", "不再有难题"),
                            notice.replace("仍有挑战", "事情如此"),
                            notice.replace("只要大家一起努力，", ""),
                            notice.replace("值得期待", "不值得期待")):
                path.write_text(damaged, encoding="utf-8")
                with self.assertRaises(EvalError):
                    check(self.cases["01"], path)
            for wording in ("重新认识问题的成果", "认知升级的机会", "安排审批的机会", "更新认知的机会，已经提升了认知",
                            "重新认识的机会，已经加深了认识"):
                path.write_text(notice.replace("重新认识问题的机会", wording), encoding="utf-8")
                with self.assertRaises(EvalError):
                    check(self.cases["01"], path)

    def test_repeated_actions_are_distinct_from_new_verbal_clutter(self):
        case = self.cases["38"]
        start = "给木琴挑槌子，我把三种槌子都试敲过了。"
        rhythm = "敲一下，等一等，再敲一下。"
        draft = start + rhythm + "等前一声散了，我才能听清后一声的起头。最后挑的，还是第一种。"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for valid in (draft, draft.replace(start, "为木琴选槌子，我敲过三种。")):
                path.write_text(valid, encoding="utf-8")
                check(case, path)
            for damaged in (
                draft.replace("三种", "两种"),
                draft.replace("都试敲过了", "都敲了一遍"),
                draft.replace("槌子", "琴键"),
                draft.replace("都试敲过了", "都试敲了敲"),
                draft.replace(rhythm, "敲两下。"),
                draft.replace(rhythm, rhythm * 2),
                draft.replace("第一种", "第二种"),
            ):
                with self.subTest(text=damaged), self.assertRaises(EvalError):
                    path.write_text(damaged, encoding="utf-8")
                    check(case, path)

    def test_reader_actions_and_unknown_actors(self):
        examples = [
            ("61", "今天在黄荆巷旧礼堂做灯，看看纸的厚薄对透光有什么影响。薄纸和厚纸每人各拿一张，四个人共用一盏小灯。"
             "纸和灯都不用自己带。用夹子把两张纸的长边夹在一起，围成筒，套在灯外面。看看哪边更亮。",
             [("黄荆巷", ""), ("每人各", ""), ("四个人", "两个人"), ("长边", "短边"), ("不用", "要")]),
            ("62", "我在老车站碰见一位师傅，正给长凳刷漆。隔壁补鞋的探出头来喊：“小舅，吃饭了！”"
             "师傅没回头。我在旁边等了一会儿，他才放下刷子。我不知道两人什么关系，也没问师傅姓什么。",
             [("师傅没回头", "小舅没回头"), ("小舅，", "舅舅，"), ("不知道", "知道"), ("没问", "问了")]),
            ("63", "周六同一张预约单分开到场才要换纸票\n已有纸票的请直接走北门。需要换票的请先到院内东窗。"
             "院内西窗只退票。北门只验票，不换票。其余人也可在北门出示预约码进场。",
             [("同一张预约单", ""), ("分开到场", ""), ("预约码", "身份证"), ("东窗", "西窗")]),
            ("64", "阿汶，咱爸那件褂子，真叫你说着了，袖子短了一截。\n\n"
             "你信里说你那儿有一样颜色的布。这周要是用不着，能不能先剪两条给我寄来？"
             "上回的蓝线我这儿还有，甭寄了。\n\n"
             "你别跟爸说啊。上回改完，他跟人显摆了半条街，说自个儿又长个儿了。",
             [("显摆", "炫耀"), ("两条", "三条"), ("先剪", "赶紧剪"), ("这周", "今天")]),
            ("59", "两家分馆试用新排班表，调整了排班，也给了我们重新认识读者需求的机会。"
             "东馆比平时多开了一晚，西馆没加夜场。多少读者愿意晚上来，还不清楚。",
             [("机会", "结果"), ("东馆", "两家分馆"), ("没加", "加了")]),
            ("60", "上周给广播剧选片尾曲，我把四段小样都试听了。别急，别急。说到第二个“急”，那声锣才进来。我还没选定。",
             [("试听了", "试听了听"), ("试听了", "各听一次"), ("别急，别急", "别急"), ("没选定", "选定了")]),
            ("58", "台口这排孔，我们起初猜是通风用的。查了老图纸，走访了木工，才大致弄清楚。"
             "木工说是用来穿绳子的。楼上那排孔，我们还只是猜，可能是走线用的。",
             [("大致弄清楚", "还只能猜"), ("可能是", "就是"), ("大致弄清楚", "完全确定")]),
            ("58", "起初我们猜台口这排孔用来通风。查过老图纸，又问了当年的木工，才弄得比较清楚。"
             "木工说装幕布时绳子从这些孔穿过。楼上那排孔，我们还只是猜，可能是走线用的。",
             [("比较清楚", "八九不离十"), ("比较清楚", "一清二楚"), ("还只是猜，可能是", "知道是")]),
            ("57", "月底还开不开？我也想知道啊。\n\n这周来听唱片，带上借阅证在门口登记。老位置，靠窗那张桌子。",
             [("还开不开？", "还开。"), ("这周", "怎么办呢？这周"), ("借阅证", "身份证")]),
            ("56", "去年开馆那天，我们用旧海报包了十本图册。柜子里又攒了半箱纸，周五大家可以拿来折船，不用报名。",
             [("柜子里又", "这阵子柜子里又"), ("半箱纸", "半箱旧海报"), ("不用报名", "要报名")]),
            ("53", "老郑觉得，摊位不够是表象，更深的问题是排班不合理。谁影响了谁，他没下结论。\n\n"
             "我不是不想摆，我是不敢摆。去年那场雨，唉，别提了。",
             [("摊位不够是表象，更深的问题是排班不合理", "排班不合理导致摊位不够"),
              ("没下结论", "下了结论"), ("唉，", "")]),
            ("54", "我在店里管烤箱。今早，我逐块检查了这两盘饼干。边角那块，咳，我自己吃了。"
             "店里的公告写着：“周六可以来店里尝尝。”爱吃焦一点的就收藏这条，周六好找地址。槐叶巷 6 号",
             [("来店里", "进店"), ("逐块", ""), ("收藏", "转发"), ("尝尝。”", "尝尝。”免费试吃。")]),
            ("55", "试镜录像里，阿绮做了个要放下杯子的动作。导演数到三，她才把杯子放到桌上。"
             "回看时，助理标记了这段录像。导演说：“一，二，三。别抢。”",
             [("做了个要放下杯子的动作", "把杯子放下了"), ("她才", "她就"), ("助理", "导演"), ("别抢", "别急"), ("才把", "才又把")]),
            ("52", "西窗边那排书架专放馆藏画册。从那里借走的馆藏画册，请借阅人在闭馆前放回原处。",
             [("从那里借走", "借走"), ("放回原处", "放回前台"),
              ("借走的馆藏画册", "借走的画册"), ("闭馆前", "闭馆后"), ("借阅人", "管理员")]),
            ("52", "西窗边那排书架专放馆藏画册。您从这排书架上借走的馆藏画册，请在闭馆前全部放回原位。",
             [("您从这排书架上", "您在本馆"), ("请在", "请管理员在"), ("闭馆前", "闭馆后"),
              ("您从", "别人从"), ("借走的馆藏画册", "借走的画册")]),
            ("51", "车队给住在东苑、下班后赶不上末班车的夜班员工留了一辆小巴。所有夜班员工都收到了集合地点的通知。",
             [("车队给住在东苑、下班后赶不上末班车的夜班员工", "东苑的夜班员工下班后都赶不上末班车。车队给他们"),
              ("东苑、下班后", "东苑或下班后"), ("所有夜班员工都", "只有住在东苑的夜班员工都"),
              ("一辆小巴", "两辆小巴"), ("所有夜班员工都", "部分夜班员工")]),
            ("50", "只要周四前把表交上去，沈老师就给方家留个名额。罗家还在候补，已经问过能否加座。接待处还没答复。",
             [("沈老师就给", "沈老师就不会给"), ("周四前", "周四后"), ("把表交上去", "把表填好"), ("把表交上去", "把表留好。交上去")]),
            ("50", "周四前交表，沈老师就给方家留个名额。罗家还在候补，已经问过能否加座。接待处还没答复。",
             [("沈老师就", "沈老师说他就"), ("方家", "罗家"), ("已经问过", "想问"), ("还没答复", "已经答复")]),
            ("49", "秋平负责修补戏服。小孟一针一针拆了针脚。谁把花边缝回去的，账上没记。",
             [("秋平负责", "秋平亲手"), ("小孟", "秋平"), ("谁把花边缝回去的", "小孟缝回了花边")]),
            ("47", "如果有人退出，前台会按登记顺序联系候补家长，问问您还愿不愿意来。您答应来以后，前台会把位置留到当天傍晚。",
             [("您答应来以后", "您接到通知后"), ("来以后", "来以前"), ("当天", "次日"),
              ("您答应", "前台答应"), ("问问您", "问问其他人")]),
            ("47", "有人退出，前台会按登记顺序联系候补家长，问问您是否愿意来。您答应后，前台会把位置留到当天傍晚。",
             [("您答应后", "您还没答应"), ("您答应后", "跟您联系后"), ("当天", "次日")]),
            ("47", "有人退出，前台会按登记顺序联系候补家长，问问还愿不愿意来。您答应后，前台会把位置给您留到当天傍晚。",
             [("问问还", "问问别的家长还"), ("您答应后", "联系上您后"), ("您答应后", "您答应前"),
              ("您答应后", "老师答应后"), ("当天傍晚", "第二天傍晚")]),
            ("47", "有人退出，前台会按登记顺序联系候补家长，问他们是否愿意来。家长答应后，前台会把位置留到当天傍晚。",
             [("是否愿意来", "是否愿意来并直接分配座位"), ("会把位置留到", "会尽量保留到"), ("答应后", "接电话后"), ("答应后", "答应前")]),
            ("48", "小安和阿苗在渡口碰面。两人手里各提着一只篮子。她把篮子往脚边一放。后来上船的是谁？照片背面写的是阿苗。",
             [("两人手里各", "两人中，其中一人手里"), ("写的是阿苗", "写的是小安"), ("她把", "小安把")]),
            ("48", "小安和阿苗在渡口碰面，手里各提着一只篮子。她把篮子往脚边一放。照片背面写着，上船的是阿苗。",
             [("各提着", "合提着"), ("各提着一只", "各提着两只"), ("小安和", ""), ("她把", "小安把")]),
            ("48", "小安和阿苗在渡口碰面。两人各提一只篮子。她把篮子往脚边一放。照片背面写着，上船的是阿苗。",
             [("她把", "小安把"), ("她把", "阿苗把"), ("上船的是阿苗", "上船的是小安")]),
            ("48", "小安和阿苗在渡口碰面，两个人手里都提着一只篮子。她把篮子往脚边一放。"
                   "至于后来是谁上了船，照片背面写的是阿苗。",
             [("上了船", "没上船"), ("两个人手里都", "一人手里"), ("写的是阿苗", "写的不是阿苗")]),
            ("48", "小安和阿苗在渡口碰面，两人手里各提着一只篮子。她把篮子往脚边一放。"
                   "至于后来是谁上的船，照片背面写的是阿苗。",
             [("上的船", "未上船"), ("写的是阿苗", "写的是小安"), ("她把", "阿苗把")]),
            ("45", "雨声一起，阿鹿往回拉了拉帘子。灯灭后，她才把帘子拉严。",
             [("往回拉了拉", "拉了回来"), ("灯灭后", "灯灭前"), ("拉严", "拉了拉")]),
            ("46", "有人说纸厂早年养过蚕，新发现的账页为这种说法提供了佐证。账页上写着买桑叶。",
             [("有人说", "可以确认"), ("提供了佐证", "提供了确凿证明"), ("买桑叶", "养蚕"), ("买桑叶", "一笔买桑叶的账")]),
            ("43", "鲁宁周一回来，样片周三才到。样片到的当天，鲁宁交给马秋。马秋看完，鲁宁再把样片带走。",
             [("周一", "周四"), ("样片到的当天", "回来后当天"), ("鲁宁再", "她再")]),
            ("44", "南墙这里还不能排除屋顶渗水。北墙这边，师傅看到接头漏水，换了接头，墙脚就干了。",
             [("不能排除", "肯定是"), ("北墙这边", "北墙也可能漏水"), ("漏水", "没拧紧")]),
            ("42", "窗下的长凳专门给等船的人放行李。矮钩是木匠特意给孩子们挂书包做的。靠门那只松了，先别挂东西。",
             [("放行李。", "放行李做的。"), ("木匠特意", "现在"), ("别挂东西", "挂轻的")]),
            ("39", "林老师，东厅还是西厅，请您周四中午前确定。两间厅的录音今晚送去。东厅的录音是上周换窗帘前录的。",
             [("确定", "回信确认"), ("确定", "听完后再决定"), ("周四中午前", "周五前")]),
            ("40", "借望远镜带借用卡就行。上个月我们办了场演示，隔壁学校的金老师教调焦。我忙着搬椅子，没赶上开头。",
             [("就行", "就行，我们会教"), ("金老师", "同学"), ("上个月", "平时")]),
            ("41", "请看右手边的木箱。老剧场撤座椅时发现了它。道具师把它从楼上搬下来，一直放在后台。它原来装什么，还不清楚。",
             [("右手边", "左手边"), ("时发现", "时道具师发现"), ("还不清楚", "已经清楚了")]),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for key, draft, errors in examples:
                case = self.cases[key]
                path.write_text(draft, encoding="utf-8")
                check(case, path)
                for before, after in errors:
                    with self.subTest(case=key, change=after), self.assertRaises(EvalError):
                        path.write_text(draft.replace(before, after), encoding="utf-8")
                        check(case, path)

    def test_technical_tradeoffs_keep_all_metrics_and_no_direction(self):
        draft = ("【门检】判断：AI 高频写作症状 | 证据：动词拖沓\n终稿\n"
                 "context window 扩展会影响 latency。throughput 和首 token 延迟分别影响离线和交互式任务。"
                 "现有方案会压缩 KV cache，或者对 attention 进行稀疏化。"
                 "不同方法会改变速度、显存占用和输出质量，不能只看一个指标。\n"
                 "【打磨报告】\n· 结构：先说影响\n· 语言：简化动词\n· 保留：「现有方案会压缩 KV cache」")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            case = self.cases["03"]
            path.write_text(draft, encoding="utf-8")
            check(case, path)
            plural = draft.replace("不同方法", "这些做法都")
            path.write_text(plural, encoding="utf-8")
            check(case, path)
            for before, after in [("会改变", "不会改变"), ("会改变", "会提高速度，改变"),
                                  ("首 token 延迟分别影响", "首 token 延迟影响离线任务，另有指标影响")]:
                path.write_text(plural.replace(before, after), encoding="utf-8")
                with self.subTest(change=after), self.assertRaises(EvalError):
                    check(case, path)
            for before, after in [("会改变", "不会改变"), ("会改变", "会改善"),
                                  ("速度、显存占用和输出质量", "不同指标"), ("不能", "能")]:
                with self.subTest(change=after), self.assertRaises(EvalError):
                    path.write_text(draft.replace(before, after), encoding="utf-8")
                    check(case, path)

    def test_reports_distinguish_evidence_and_requirements(self):
        start = "【门检】判断：AI 高频写作症状 | 证据：重复设问和排比\n终稿\n"
        report = "\n【打磨报告】\n· 结构：先说事实\n· 语言：删去设问\n· 保留：「{}」"
        examples = [
            ("11", "周一测试发现 2 个阻断问题，负责人周二请假，发布推迟到周四。"
             "协作机制没能运转。我们关注团队的执行力。这个版本更新了功能，也体现了流程上的优化。团队在走向成熟。",
             "周一测试发现 2 个阻断问题", "体现了流程上的优化", ["完成了流程上的优化", "实现了流程上的优化", "改了流程"]),
            ("11", "周一测试发现 2 个阻断问题，负责人周二请假，发布推迟到周四。"
             "协作机制没能运转。我们关注团队的执行力。这个版本更新了功能，也体现了流程的优化。团队在走向成熟。",
             "周一测试发现 2 个阻断问题", "体现了流程的优化", ["完成了流程优化", "实现了流程的优化", "优化了流程"]),
            ("18", "周一的评审漏查了 2 个账号。周二的迁移丢失了 7 条日志。周三的通知延迟了 10 分钟。"
             "故障发生时间、受影响对象、恢复结果三项须分别填写，不得合并。负责人说：“该检查的检查，该记录的记录，该通知的通知。”",
             "周一的评审漏查了 2 个账号。", "须分别填写", ["建议分别填写", "无须分别填写", "非必填"]),
            ("18", "周一的评审漏查了 2 个账号。周二的迁移丢失了 7 条日志。周三的通知延迟了 10 分钟。"
             "故障发生时间、受影响对象、恢复结果均须单独填写，不得合并。负责人说：“该检查的检查，该记录的记录，该通知的通知。”",
             "周一的评审漏查了 2 个账号。", "须单独填写", ["无须单独填写", "不须单独填写", "可选填", "建议单独填写"]),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for key, draft, excerpt, target, bad in examples:
                valid = start + draft + report.format(excerpt)
                path.write_text(valid, encoding="utf-8")
                check(self.cases[key], path)
                for wording in bad:
                    with self.subTest(case=key, change=wording), self.assertRaises(EvalError):
                        path.write_text(valid.replace(target, wording), encoding="utf-8")
                        check(self.cases[key], path)

    def test_equivalent_wording_still_requires_the_relevant_detail(self):
        variants = [
            ("04", "【门检】判断：不确定 | 证据：渠道未知 | 行动：请确认用在品牌广告还是自媒体，哪些话须照留。", "用在品牌广告还是自媒体"),
            ("04", "【门检】判断：不确定 | 证据：发布场景不明 | 行动：请确认用于品牌广告还是自媒体，哪些话须保留。", "用于品牌广告还是自媒体"),
            ("05", "【门检】判断：AI 高频写作症状 | 证据：地址未填\n终稿\nXX 路\n"
             "【打磨报告】\n· 结构：无\n· 语言：无\n· 保留：「XX 路」\n【需作者确认】\n请补全路名。", "路名"),
            ("06", "团队正在完善协作机制，提高效率。", "协作机制"),
        ]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reply.md"
            for key, valid, detail in variants:
                with self.subTest(case=key):
                    path.write_text(valid, encoding="utf-8")
                    check(self.cases[key], path)
                    path.write_text(valid.replace(detail, "细节"), encoding="utf-8")
                    with self.assertRaises(EvalError):
                        check(self.cases[key], path)

    def test_uncertain_use_requires_a_question_about_context_and_protected_text(self):
        gate = "【门检】判断：不确定 | 证据：发布场景和定稿范围不明 | 行动："
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reply.md"
            for question in ("准备发在哪里？", "这段话打算用在什么场合？", "发布平台是哪里？",
                             "这段话准备在哪儿发布？", "准备在哪个平台投放？"):
                path.write_text(gate + question + "哪些话需要原样保留？", encoding="utf-8")
                check(self.cases["04"], path)
            for reply in (
                "请确认发布日期和定稿内容。", "哪天发布定稿？", "请确认是否需要润色发布并保留标题。",
                "准备发在哪里？", "请确认哪些话需要原样保留。",
                "准备发在哪里？哪些话需要原样保留？\n终稿\n试听一下。",
                "请确认发布渠道及须照留的内容。\n## 终稿\n试听一下。",
            ):
                path.write_text(gate + reply, encoding="utf-8")
                with self.subTest(reply=reply), self.assertRaises(EvalError):
                    check(self.cases["04"], path)

    def test_correction_can_stand_but_repetitive_contrast_must_change_on_request(self):
        case = self.cases["09"]
        source = read_text(case.fixture).strip()
        deadline = source.split("。")[1] + "。"
        report = f"\n【打磨报告】\n· 结构：保留纠错\n· 语言：无\n· 保留：「{deadline}」"
        reply = "【门检】\n终稿\n" + source + report
        emotion = ("【门检】判断：已有可辨识声口（已授权编辑）\n终稿\n"
                   "周三我在公园等了他半小时。我气的是他一直没告诉我他会晚到，倒不是气他迟到。"
                   "我不图他道歉，就想让他下次提前说一声。")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reply.md"
            for key, valid, errors in (
                ("09", reply, (("不是退款", "已经退款"), ("尚未结算", "已经结算"),
                               ("。银行", "。钱已经退回。银行"), ("通常", "一定"), ("日内", "日后"))),
                ("10", emotion.replace("我不图他道歉", "我图的也不是他道个歉"),
                 (("我图的也不是", "我图的就是"), ("道个歉", "安慰我"), ("倒不是气他迟到", "光是他迟到就让我生气"))),
                ("10", emotion, (("没告诉我", "告诉过我"), ("提前", "事后"),
                                 ("我气的是", "我不是气他迟到，而是气"))),
            ):
                path.write_text(valid, encoding="utf-8")
                check(self.cases[key], path)
                for old, new in errors:
                    self.assertIn(old, valid)
                    path.write_text(valid.replace(old, new, 1), encoding="utf-8")
                    with self.subTest(case=key, change=new), self.assertRaises(EvalError):
                        check(self.cases[key], path)

    def test_embedded_cases(self):
        valid = {
            "26": "我给四只椅脚都贴了毡垫。它该晃还是晃。",
            "27": read_text(self.cases["27"].fixture),
            "28": "## 取件提醒\n\n- {{姓名}}，请于周五 17:00 前到一楼前台取件。\n- 代领时，请出示取件码。",
            "29": "请确认读书会的房间号是 302 还是 305？",
        }
        invalid = {
            "26": valid["26"].replace("它该晃还是晃。", "它还是晃。"),
            "27": valid["27"].replace("好笑", "可笑"),
            "28": valid["28"] + "\n- 另行通知。",
            "29": "先按 302 室安排，还是 305 室？",
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "draft.md"
            for key, draft in valid.items():
                case = self.cases[key]
                path.write_text(draft, encoding="utf-8")
                check(case, path)
                for damaged in (invalid[key], "终稿\n" + draft, "```\n" + draft + "\n```"):
                    with self.subTest(case=key, output=damaged), self.assertRaises(EvalError):
                        path.write_text(damaged, encoding="utf-8")
                        check(case, path)
