# 機器人大戰怪獸（暫名《盆地戰線》）平衡模擬：交接

- 企劃：C:/Users/sheep/code/obsidian/Projects/機器人大戰怪獸/設計企劃.md（第 12 節用的就是這裡的數字）
- 私人頁面：https://claude.ai/artifact/3Yurdip8PpxCko5J7V9gK3
- sim2.py：回合制 Monte Carlo 模型，雙方各用一組簡單規則玩，戰鬥是戰力加權的總和結算
- final.py：最後一組參數（base_income=30, gain=1.2, dmg_k=3.0, atk_ratio=0.7, mloss=1.2, relief_at=8, relief_k=0.6, rally=0.08, kill_hp=0.25, dorm_n=2）跑出 sim_results.json 和 traces.json
- 執行：PYTHONIOENCODING=utf-8 python final.py
- 模型沒有包含：電力、無人機站、防衛砲台、避難所、演化分支、出口類型。第 0b 階段要移植成 TypeScript 規則核心的無頭框架
