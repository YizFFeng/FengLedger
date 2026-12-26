# FengLedger · 本地账本

[YizFFeng](https://github.com/YizFFeng)　/　[实用工具](https://github.com/YizFFeng#实用工具) · [仅限非商业使用](LICENSE)

用一份本地账本记录现金、微信、支付宝和银行卡的收支。按月设预算，查看各类开销和结余，也可以导出 JSON 备份。

[下载 Windows 版](https://github.com/YizFFeng/FengLedger/releases/latest) · [备份与恢复](#备份与恢复) · [源码构建](#构建)

> **更新前请先关闭程序，另存一份同目录的 `账本数据.json`。** 导入备份会覆盖当前账目。

![用虚构数据展示月度预算、支出构成和最近流水](docs/preview.png)

*浏览器版概览，图中 7 笔收支均为虚构示例。*

## 开始使用

安装 Microsoft Edge WebView2 Runtime，将 `FengLedger.exe` 放在可写的独立文件夹中，双击运行。点「记一笔」，选择收支类型、分类和账户，输入金额并保存，再到概览查看汇总。

## 备份与恢复

桌面版优先将账目保存在程序旁的 `账本数据.json`。浏览器版使用独立的浏览器存储。两者之间请通过导出和导入备份迁移。

恢复前先备份现有账目。可先在独立的浏览器配置中打开 [记账本.html](记账本.html) 的本地副本，导入备份，核对记录数和月结余。请勿把账本文件提交到公开仓库。

## 构建

安装 Python 3 和 Microsoft Edge WebView2 Runtime，在项目根目录执行以下命令。

~~~powershell
python -m pip install -r requirements.txt
python build.py
~~~

打包后运行 dist/账本.exe。构建脚本会将记账本.html 临时复制为 app.html，供启动器加载。

自测会写入测试数据，请在没有真实账本的独立目录中测试。

## 许可与第三方组件

**© 2026 [jufeng121](https://github.com/YizFFeng) · [Personal NC-SA 1.0](LICENSE) · 未经书面许可禁止商用**

原创部分可免费用于非商业用途，允许学习、修改和免费分享。分发改版须保留署名、标明修改、公开完整对应源码并沿用相同许可。商业授权可通过本仓库联系作者。

Non-commercial use only. Credit the author, identify changes and publish corresponding source under the same terms when sharing modifications.

pywebview 适用 BSD-3-Clause，pythonnet 和 Bottle 适用 MIT。WebView2 遵循 Microsoft 条款，Python、PyInstaller 及其他运行组件各自保留原许可。
