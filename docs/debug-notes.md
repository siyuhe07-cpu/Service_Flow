\# 踩坑笔记



\## Day 1 在 PowerShell 输入业务问题时报错



\- 现象：输入「查退款进度」后，PowerShell 报 `CommandNotFoundException`。

\- 原因：当时窗口显示的是 `PS ...>`，PowerShell 把这段文字当作命令执行了。

\- 修复：先运行 `python -B .\\src\\main.py`，看到「请输入售后诉求」后再输入「查退款进度」。

\- 验证：输入 `TEST-001`，程序返回「订单 TEST-001：退款已受理」。

