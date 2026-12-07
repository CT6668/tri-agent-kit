# 三张可复制的 XML 提示词卡

初始化同一个项目目录后，将每个代码块整段复制到对应角色的会话。🟨 标出每一棒的关键动作。演练可使用自己的横版月洞门静帧，保存到 `assets/plates/shot_01_moongate.png`。

## 1. 项目总经理 · 定规格

🟨 **目标、范围、终验条件 → `.collab/spec.md`**

```xml
<prompt>
  <role>项目总经理</role>
  <context>三个角色共用当前项目目录。先读取 AGENTS.md 和 .collab/spec.md。</context>
  <goal>把一张横版月洞门静帧制作成一段向门洞缓慢推进的镜头，供下一棒剪辑。</goal>
  <constraints>
    <input>assets/plates/shot_01_moongate.png</input>
    <scope>只规划一个镜头。教学画面使用竖屏外框，保留原图比例。</scope>
    <acceptance>门洞圆心保持居中，推进平稳，连放下一镜时圆心没有明显跳动。</acceptance>
  </constraints>
  <deliverable>.collab/spec.md</deliverable>
  <instructions>只更新规格书。写清目标、范围、输入、预期交付物 assets/clips/shot_01.mp4 和验收条件。有缺失输入就在待确认项里注明。</instructions>
  <handoff>告诉总工程师去哪里读规格，以及哪些条件还要确认。</handoff>
</prompt>
```

## 2. 总工程师 · 发任务卡

🟨 **目标、交付文件、验收条件 → `.collab/task-card.md`**

```xml
<prompt>
  <role>总工程师</role>
  <context>读取 AGENTS.md 和 .collab/spec.md。以当前项目规格为准，拆出一个可独立验收的月洞门镜头任务。</context>
  <task_card file=".collab/task-card.md">
    <goal>写明输入 assets/plates/shot_01_moongate.png，以及让镜头缓缓推进的目标。</goal>
    <deliverable>写明输出 assets/clips/shot_01.mp4，并说明下一棒用它剪辑。</deliverable>
    <acceptance>逐条写成可勾选的验收条件：圆心居中、原图比例、推进平稳、与下一镜衔接时圆心不跳。</acceptance>
  </task_card>
  <instructions>写好任务卡，在 .collab/tasks.md 登记任务和状态，在 .collab/dispatch-log.md 登记派给执行牛马。发现规格冲突就写明具体问题，由项目总经理补齐后再发单。</instructions>
  <handoff>把任务卡路径和需要提前准备的输入告诉执行牛马。</handoff>
</prompt>
```

## 3. 执行牛马 · 交文件

🟨 **交付指定文件并逐条自查 → `.collab/handoff.md`**

```xml
<prompt>
  <role>执行牛马</role>
  <context>读取 AGENTS.md、.collab/spec.md 和 .collab/task-card.md，再确认输入静帧可用。</context>
  <goal>按任务卡完成月洞门推进镜头。</goal>
  <deliverable>assets/clips/shot_01.mp4</deliverable>
  <instructions>只改指定交付文件和交接记录。输入或制作工具缺失时，记录缺项，不能声称已经产出文件。</instructions>
  <self_check>打开成品，检查圆心、原图比例和推进是否平稳。连放下一镜复核切点，缺少下一镜时标为待复核。</self_check>
  <handoff file=".collab/handoff.md">记录任务卡和交付文件的相对路径、逐条自查结果与待复核项。下一棒由总工程师复核并更新任务状态，再交项目总经理终验。</handoff>
</prompt>
```
