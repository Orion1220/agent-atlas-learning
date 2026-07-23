# ============================================================
# 练习1：用 Python 调用 GitHub API，抓取用户的 follower 数量
# ============================================================

# --- 语法基础：import ---
# import 的意思是"导入工具箱"。
# Python 自带很多功能，但有些功能装在额外的"工具箱"里，
# 你要用 import 把它拿进来才能用。
# 格式：import 工具箱名字
# 下面这行导入了 requests 工具箱，它专门用来跟网站/API 通信。


# --- 语法基础：变量 = 值 ---
# 等号 = 在 Python 里不是"等于"，而是"把右边的值装进左边的盒子"。
# 盒子名字自己起（叫 url），盒子里装的是一个字符串。
#
# --- 语法基础：字符串 ---
# 字符串就是一段文字，用引号包起来。
# Python 里单引号 '...' 和双引号 "..." 都能用，效果一样。
# 下面这个字符串是一个网址（URL）。



# --- 语法基础：调用函数 ---
# 函数就是一个"做某件事的机器"。
# 格式：工具箱.函数名(参数)
#       ↑        ↑      ↑
#       从哪个    叫什么  传什么给它
#       工具箱里拿
#
# requests.get(url) 的意思是：
#   用 requests 工具箱里的 get 函数，向 url 这个网址发一个 GET 请求。
#   GET 请求 = "我要拿数据"，就像浏览器输入网址回车一样。
#
# 返回值：服务器给你的一大包数据，装进 response 这个盒子。



# --- 语法基础：.json() 方法 ---
# response 是一个"响应对象"，里面装着服务器返回的所有东西。
# .json() 是一个方法（方法就是"对象自带的功能"），
# 它把服务器返回的 JSON 字符串转成 Python 的字典。
#
# 什么是 JSON？就是一种数据格式，长这样：
#   {"login": "torvalds", "followers": 312872}
# 你可以把它理解成"贴了标签的盒子"：
#   标签 "login"  → 盒子里的内容 "torvalds"
#   标签 "followers" → 盒子里的内容 312872
#
# .json() 把 JSON 转成 Python 字典后，你就能用 ["标签"] 取内容了。



# --- 语法基础：字典取值 ---
# 字典 是 Python 里的一种容器，里面存着很多"标签→值"的对应关系。
# 格式：字典名["标签名"]
# 下面这行的意思是：从 data 这个字典里，取出标签为 "followers" 的值。
# 取出来的值放进 follower_count 这个盒子里。
#
# data 字典里有哪些标签？
#   "login"       → GitHub 用户名
#   "followers"   → 粉丝数
#   "public_repos"→ 公开仓库数
#   "name"        → 真实姓名
#   还有几十个，你可以自己试试换标签看结果



# --- 语法基础：print() 和 f-string ---
# print() 是 Python 内置函数，作用是把括号里的内容打印到屏幕上。
#
# f"..." 叫 f-string（f 字符串），f 是 format（格式化）的缩写。
# 普通字符串："你好"
# f-string：  f"你好，{变量名}"
# f-string 花括号 {} 里的东西会被替换成变量的实际值。
#
# {follower_count:,} 里的 :, 是什么意思？
#   : 后面是"格式化规则"
#   , 表示"加千分位逗号"
#   312872 → 312,872
#   不加 :, 的话就是原样输出 312872



import requests
url = "https://api.github.com/users/torvalds"
response = requests.get(url)
data = response.json()
follower_count = data["followers"]
print(f"Linus Torvalds 有 {follower_count:,} 个 follower")