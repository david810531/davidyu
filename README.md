# 計算機程式

這是一個使用 Python 撰寫的安全命令列計算機，可以計算基本算術表達式。

## 功能

- 加法、減法、乘法、除法
- 整數除法、取餘數、次方
- 括號與正負號
- 互動模式與單次運算模式
- 使用 Python AST 解析，避免執行任意程式碼

## 使用方式

單次計算：

```bash
python3 calculator.py "2 + 3 * 4"
```

互動模式：

```bash
python3 calculator.py
```

在互動模式中輸入 `q`、`quit` 或 `exit` 可以離開。

## 執行測試

```bash
python3 -m unittest
```
