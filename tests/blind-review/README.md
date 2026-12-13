# 小型人工盲评

这个 benchmark 比较两个版本的实际输出，不把旧输出当标准答案。评分人看到原文、请求和随机化后的 A / B，不知道哪份来自基线或候选版本。普通模式展示终稿正文；若输出含 `【需作者确认】`，该区块也随终稿展示，以便评价占位符、引用与逻辑风险是否正确交付。`【打磨报告】` 不进入盲评。

## 准备输出

在相同模型、相同设置、彼此隔离的干净会话里，分别运行 `tests/eval-manifest.txt` 中除敏感信息样本 07 外的全部案例。把输出保存为：

```text
<baseline-dir>/01-output.md ... 29-output.md（不含 07）
<candidate-dir>/01-output.md ... 29-output.md（不含 07）
```

案例清单从 manifest 读取。案例 04、15 和 29 只评价是否正确提问或停手，单独记录，不计入成稿文风评分。敏感信息样本 07 用 `tests/check-runs.sh` 做通过 / 失败检查，不进入文风盲评。

## 生成盲评包

```bash
python3 tests/blind-review/prepare.py \
  --baseline-dir <baseline-dir> \
  --candidate-dir <candidate-dir> \
  --baseline-skill <baseline-skill.md> \
  --candidate-skill <candidate-skill.md> \
  --model <model> \
  --settings <shared-settings> \
  --out-dir tests/runs/blind-review
```

评审包的两份文件一起写入目标目录，已有包会被保留。

- `review.md`：交给评分人，包含原文、请求和 A / B。案例有内容或表达核对项时也会列出。
- `answer-key.json`：尽量平衡的版本映射、skill 文件摘要及模型 / 设置记录，评分结束前不要打开。

每个案例分别判断：

1. **事实与原意**：有没有遗漏、发明或改变关系。
2. **语体与声口**：正式程度和原文声音是否保持。
3. **自然度**：AI 套话、翻译腔和机械结构是否减少。
4. **克制**：有没有把真人表达、术语或必要结构过度清洗。

四项各打 1–5 分，再选 `A`、`B` 或 `平局`，并写一句能指向具体文本的理由。至少两名评分人独立完成；评分结束后再用 `answer-key.json` 解盲。版本只有在事实与原意不退步，且自然度或克制有稳定改善时才算更好。
