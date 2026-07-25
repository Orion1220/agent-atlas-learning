import requests
import yaml
import os
from dotenv import load_dotenv

token = os.getenv("GITHUB_TOKEN")
url = "https://github.com/user"
headers = {"Authorization": f"Bearer {token}"}
response = requests.get(url, headers=headers)
data = response.json()

profile = {
    "username": data["login"],
    "name": data.get("name","未设置"),
    "followers": data["followers"],
    "public_repos": data["public_repos"],
    "created_at": data["created_at"],
}

with open("stage0/github_profile.yaml", "W", encoding="utf-8") as f:
    yaml.dump(profile, f, allow_unicode=True)
print("数据已保存到 github_profile.yaml")

with open("github_profile.yaml", "r", encoding="utf-8") as f:
    saved = yaml.safe_load(f)

print("=" * 40)
print("    我的 Github 学习档案")
print("=" * 40)
print(f' Github 用户名: {saved['username']}')
print(f' 真实姓名: {saved["name"]}')
print(f' Followers 数: {saved['followers']}')
print(f' 公开出库数: {saved['public_repos']}')
print(f' 账号创建于: {saved['created_at']}')
print("=" * 40)







