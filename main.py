"""Bluesky API 示例（Bluesky API in Python）。

  python main.py profile bsky.app                       # 用户资料 / profile
  python main.py posts bsky.app --out posts.csv         # 用户帖子 / posts
  python main.py followers bsky.app --out followers.csv # 粉丝列表 / followers
  python main.py people journalist --out people.csv     # 搜人 / search people
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("profile", help="用户资料 / user profile")
    pr.add_argument("username")
    po = sub.add_parser("posts", help="用户的帖子 / a user's posts")
    po.add_argument("username")
    f = sub.add_parser("followers", help="粉丝列表 / followers")
    f.add_argument("username")
    pe = sub.add_parser("people", help="按关键词搜人 / search people")
    pe.add_argument("keyword")
    for x in (pr, po, f, pe):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "profile":
        rows, charged = fetch("profile", {"username": a.username})
    elif a.cmd == "posts":
        rows, charged = fetch("user_posts", {"username": a.username})
    elif a.cmd == "followers":
        rows, charged = fetch("followers", {"username": a.username})
    else:
        rows, charged = fetch("search_people", {"keyword": a.keyword})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
