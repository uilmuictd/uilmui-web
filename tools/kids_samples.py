"""홈페이지 '맡기면, 한 달이 이렇게 갑니다' 어린이집 탭용 예시 3장 (원 이름 없음)."""
import pathlib
from playwright.sync_api import sync_playwright

F = "file:///home/claude/uilmui-agents/fonts/"
OUT = pathlib.Path("/home/claude/uilmui-web/img")
CSS = f"""
@font-face{{font-family:P;src:url({F}Pretendard-Medium.woff2);font-weight:500}}
@font-face{{font-family:P;src:url({F}Pretendard-Bold.woff2);font-weight:700}}
@font-face{{font-family:P;src:url({F}Pretendard-ExtraBold.woff2);font-weight:800}}
@font-face{{font-family:H;src:url({F}NanumPenScript-Regular.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:848px;height:1200px;background:#FBF6EC;font-family:P;color:#1F2A44;position:relative;overflow:hidden;padding:70px 64px}}
.k{{font-size:22px;font-weight:700;color:#3B6FB6}}
h1{{font-family:H;font-size:76px;line-height:1.05;margin-top:12px}}
.s{{font-family:H;font-size:34px;margin-top:10px;color:#41506E}}
.foot{{position:absolute;left:64px;bottom:34px;font-size:15px;color:#8A8F98}}
.star{{position:absolute;width:70px;height:70px;background:#F2C230;clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)}}
"""

WEEKLY = f"""<style>{CSS}
table{{width:100%;border-collapse:separate;border-spacing:8px;margin-top:34px}}
th{{background:#1F2A44;color:#fff;font-size:22px;padding:14px;border-radius:12px}}
td{{background:#fff;border-radius:14px;padding:16px 14px;font-size:21px;line-height:1.5;vertical-align:top;height:120px}}
td.h{{background:#F6D76B;font-weight:800;width:110px;text-align:center;vertical-align:middle;height:auto}}
.ph{{margin-top:18px;height:170px;border:3px dashed #C9C2B0;border-radius:18px;display:flex;align-items:center;justify-content:center;color:#9A9384;font-size:22px}}
</style>
<div class="star" style="right:70px;top:60px"></div>
<div class="k">주간 놀이 계획 · 12월 셋째 주</div>
<h1>함께 나누는 겨울</h1>
<div class="s">12.14(월) ~ 12.18(금) · 새싹반</div>
<table><tr><th></th><th>오전</th><th>오후</th></tr>
<tr><td class="h">월</td><td>나눔 상자 꾸미기</td><td>바깥 놀이 · 눈 모양 찾기</td></tr>
<tr><td class="h">화</td><td>고마운 분께 카드 쓰기</td><td>동화 · 장갑 한 짝</td></tr>
<tr><td class="h">수</td><td>겨울 과일 맛보기</td><td>신체 · 눈사람 체조</td></tr>
<tr><td class="h">목</td><td>성탄 노래 부르기</td><td>나눔 시장 준비</td></tr>
<tr><td class="h">금</td><td>나눔 시장 열기</td><td>한 주 돌아보기</td></tr></table>
<div class="ph">놀이 사진은 원에서 넣는 자리입니다</div>
<div class="foot">유일무이 키즈 예시 · 실제 원의 자료가 아닙니다</div>"""

EVENT = f"""<style>{CSS}
body{{background:#1F2A44;color:#fff}}
.k{{color:#F6D76B}}
.s{{color:#E8E1CF}}
.box{{margin-top:300px;background:#FBF6EC;color:#1F2A44;border-radius:28px;padding:36px 40px}}
.row{{display:flex;gap:18px;font-size:26px;padding:16px 0;border-bottom:2px dashed #D8D0BC}}
.row:last-child{{border:none}}
.row b{{width:120px;color:#3B6FB6}}
.tree{{position:absolute;right:90px;top:430px;width:0;height:0;border-left:110px solid transparent;border-right:110px solid transparent;border-bottom:250px solid #3E7B5B}}
.foot{{color:#B8BCC6}}
</style>
<div class="star" style="left:64px;top:42px;width:54px;height:54px"></div>
<div class="star" style="right:165px;top:395px"></div><div class="tree"></div>
<div class="k" style="margin-top:40px">행사 안내</div>
<h1 style="font-size:120px">성탄 나눔<br>잔치</h1>
<div class="s">아이들이 만든 작은 선물을 나눠요</div>
<div class="box">
<div class="row"><b>날짜</b>12월 24일 (목) 오전 10시</div>
<div class="row"><b>장소</b>원 강당</div>
<div class="row"><b>준비물</b>빨간색 또는 초록색 옷</div>
<div class="row"><b>부탁</b>12월 18일까지 참석 여부를 알려 주세요</div></div>
<div class="foot">유일무이 키즈 예시 · 실제 원의 자료가 아닙니다</div>"""

REPORT = f"""<style>{CSS}
body{{background:#EEF0F4}}
.mail{{background:#fff;border-radius:24px;padding:40px 42px;margin-top:30px;box-shadow:0 10px 30px rgba(0,0,0,.06)}}
.tag{{display:inline-block;background:#1F2A44;color:#fff;font-size:18px;font-weight:700;border-radius:999px;padding:6px 16px}}
h2{{font-size:38px;font-weight:800;margin-top:16px;line-height:1.3}}
.it{{border-top:1.5px solid #E6E8EC;padding:22px 0}}
.it b{{font-size:24px;display:block}}
.it p{{font-size:20px;color:#5A6172;margin-top:6px;line-height:1.5}}
.src{{font-size:16px;color:#8A8F98;margin-top:6px}}
</style>
<div class="k">원장님 소식 리포트 · 매주 금요일</div>
<div class="mail"><span class="tag">12월 셋째 주</span>
<h2>원장님, 이번 주에<br>챙기실 소식 3가지</h2>
<div class="it" style="margin-top:20px"><b>내년 보육 지원이 달라집니다</b><p>달라지는 지원 항목과 원에서 확인할 일을 정리했습니다.</p><div class="src">출처 · 교육부 보도자료</div></div>
<div class="it"><b>겨울철 감염병 예방 안내</b><p>부모님께 보낼 안내문 초안을 함께 넣었습니다.</p><div class="src">출처 · 질병관리청</div></div>
<div class="it"><b>지역 육아 지원 공모</b><p>신청 기간과 준비 서류를 모았습니다.</p><div class="src">출처 · 관할 지자체 공고</div></div></div>
<div class="mail" style="margin-top:22px"><span class="tag" style="background:#F2C230;color:#1F2A44">다음 주 체크</span>
<div class="it" style="margin-top:16px;border:none;padding-bottom:6px"><b>☐ 1월 가정통신문 일정 보내 주기</b><p>전달 말일까지 받으면 매달 초 계획을 드립니다.</p></div>
<div class="it" style="border:none;padding-top:6px"><b>☐ 성탄 잔치 참석 회신 모으기</b><p>회신 현황표를 만들어 드릴까요?</p></div></div>
<div class="foot">유일무이 키즈 예시 · 항목은 예시이며 실제 리포트는 공식 출처만 싣습니다</div>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 848, "height": 1200})
    for name, h in [("kids-weekly", WEEKLY), ("kids-event", EVENT), ("kids-report", REPORT)]:
        f = OUT.parent / "tools" / f"_{name}.html"
        f.write_text("<!doctype html><meta charset=utf-8>" + h, encoding="utf-8")
        pg.goto(f.as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / f"{name}.png"))
        f.unlink()
    b.close()
print("ok")
