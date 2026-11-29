# pairwise-brick-carving

## 领域

游戏、图形与多媒体

## 主题

砖雕实例化的切线汇合与置换细分

## 说明

切线按异步队列汇合、置换按屏幕误差细分、AO 按深度感知半径。

初始状态下 `graphics/brickcarve.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
