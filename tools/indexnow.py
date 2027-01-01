#!/usr/bin/env python3
"""빙·네이버 등 IndexNow 참여 검색 엔진에 바뀐 주소를 알립니다.

배포가 끝난 뒤(푸시하고 2분쯤) 실행: python3 tools/indexnow.py
열쇠 파일(site/{KEY}.txt)은 비밀이 아니라 사이트 주인임을 보여 주는 공개 파일입니다.
"""
import json, re, pathlib, time, urllib.request

KEY = "8415b668a523b334a33730fdd34a9f1f"
ROOT = pathlib.Path(__file__).resolve().parent.parent
URLS = re.findall(r"<loc>(.*?)</loc>", (ROOT / "site/sitemap.xml").read_text(encoding="utf-8"))
UA = {"User-Agent": "kyeol-indexnow/1.0"}


def live(url):
    try:
        return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=15).status == 200
    except Exception:
        return False


for _ in range(20):   # 배포가 끝날 때까지 최대 5분 기다림
    if live(f"https://kyeol.win/{KEY}.txt") and live("https://kyeol.win/riftseal/guide/"):
        break
    print("배포를 기다리는 중…"); time.sleep(15)
else:
    raise SystemExit("새 페이지가 아직 안 보입니다. 잠시 뒤 다시 실행해 주세요.")
body = json.dumps({"host": "kyeol.win", "key": KEY, "keyLocation": f"https://kyeol.win/{KEY}.txt", "urlList": URLS}).encode()
for ep in ("https://api.indexnow.org/indexnow", "https://searchadvisor.naver.com/indexnow"):
    try:
        r = urllib.request.urlopen(urllib.request.Request(ep, body, {"Content-Type": "application/json; charset=utf-8", **UA}), timeout=20)
        print("✓", ep, r.status, f"주소 {len(URLS)}개")
    except Exception as e:
        print("✗", ep, e)
