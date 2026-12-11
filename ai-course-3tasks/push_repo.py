"""
push_repo.py - يرفع المشروع على GitHub في ريبو واحد
====================================================
بيستخدم توكن GitHub (من الـ vault) عشان:
  1) يعمل ريبو public باسم ai-course-3tasks (لو مش موجود)
  2) يعمل git init + commit + push لكل الملفات

التشغيل:
    GITHUB_TOKEN=$(cat /path/to/token) python3 push_repo.py
"""

import os
import subprocess
import sys

import requests

REPO = "ai-course-3tasks"
HERE = os.path.dirname(os.path.abspath(__file__))


def run(cmd, **kw):
    print("$", " ".join(cmd[:3]), "...")
    return subprocess.run(cmd, check=True, cwd=HERE, **kw)


def main():
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        sys.exit("محتاج GITHUB_TOKEN في البيئة")

    headers = {"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"}
    me = requests.get("https://api.github.com/user", headers=headers, timeout=30).json()
    user = me["login"]
    print("الحساب:", user)

    r = requests.post("https://api.github.com/user/repos", headers=headers, timeout=30,
                      json={"name": REPO, "private": False,
                            "description": "AI course assignment: model comparison, LangChain chatbot, RAG project"})
    if r.status_code in (201, 422):     # 422 = موجود بالفعل
        print("الريبو جاهز")
    else:
        sys.exit(f"فشل إنشاء الريبو: {r.status_code} {r.text[:200]}")

    url = f"https://{user}:{token}@github.com/{user}/{REPO}.git"

    if not os.path.isdir(os.path.join(HERE, ".git")):
        run(["git", "init", "-b", "main"])
    run(["git", "add", "-A"])
    # لو مفيش تغييرات، commit بيرجع خطأ - بنتجاهله
    subprocess.run(["git", "-c", "user.email=agent@instinct.com", "-c", "user.name=Instinct",
                    "commit", "-m", "AI course assignment: three tasks"], cwd=HERE)
    run(["git", "remote", "remove", "origin"], stderr=subprocess.DEVNULL) if False else None
    subprocess.run(["git", "remote", "add", "origin", url], cwd=HERE)
    subprocess.run(["git", "remote", "set-url", "origin", url], cwd=HERE)
    run(["git", "push", "-u", "origin", "main", "--force"])

    print(f"\nالريبو: https://github.com/{user}/{REPO}")
    print("روابط Streamlit Cloud (main file path):")
    print(f"  https://share.streamlit.io/  ->  {user}/{REPO} main task2-chatbot/streamlit_app.py")
    print(f"  https://share.streamlit.io/  ->  {user}/{REPO} main task3-rag/streamlit_app.py")


if __name__ == "__main__":
    main()
