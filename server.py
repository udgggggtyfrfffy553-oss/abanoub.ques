from flask import Flask, request, jsonify, send_from_directory
from pathlib import Path
import sqlite3, json, time, uuid, os, datetime

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"
DB = ROOT / "quest_local.sqlite3"
ADMIN_PIN = os.environ.get("QUEST_ADMIN_PIN", "2468")

app = Flask(__name__, static_folder=str(STATIC), static_url_path="/static")

BOXES = json.loads(r"[{\"id\": \"disney_solitaire\", \"name\": \"Disney Solitaire\", \"package\": \"com.superplaystudios.disneysolitairedreams\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udff0\"}, {\"id\": \"angry_birds_2\", \"name\": \"Angry Birds 2\", \"package\": \"com.rovio.baba\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83c\udfaf\"}, {\"id\": \"summoners_war\", \"name\": \"Summoners War\", \"package\": \"com.com2us.smon.normal.freefull.google.kr.android.common\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\u2694\ufe0f\"}, {\"id\": \"hay_day\", \"name\": \"Hay Day\", \"package\": \"com.supercell.hayday\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf3e\"}, {\"id\": \"yalla_lodo\", \"name\": \"Yalla Lodo\", \"package\": \"com.yalla.yallagames\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83c\udfb2\"}, {\"id\": \"free_fire\", \"name\": \"Free Fire\", \"package\": \"com.dts.freefireth\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83d\udd25\"}, {\"id\": \"gossip_harbor\", \"name\": \"Gossip Harbor\u00ae\", \"package\": \"com.mergegames.gossipharbor\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\u2615\"}, {\"id\": \"war_machines\", \"name\": \"War Machines\", \"package\": \"com.fungames.battletanksbeta\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83d\udee1\ufe0f\"}, {\"id\": \"lords_mobile\", \"name\": \"Lords Mobile\", \"package\": \"com.igg.android.lordsmobile\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83d\udc51\"}, {\"id\": \"kingshot\", \"name\": \"Kingshot\", \"package\": \"com.run.tower.defense\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83c\udff9\"}, {\"id\": \"domino_dreams\", \"name\": \"Domino Dreams\u2122\", \"package\": \"com.screenshake.dominodreams\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83c\udc04\"}, {\"id\": \"solitaire_grand_harvest\", \"name\": \"Solitaire Grand Harvest\", \"package\": \"net.supertreat.solitaire\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf3e\"}, {\"id\": \"best_fiends\", \"name\": \"Best Fiends\", \"package\": \"com.Seriously.BestFiends\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83d\udc1b\"}, {\"id\": \"call_of_duty\", \"name\": \"Call of Duty\u00ae\", \"package\": \"com.activision.callofduty.shooter\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf96\ufe0f\"}, {\"id\": \"cookierun\", \"name\": \"CookieRun\", \"package\": \"com.devsisters.ck\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf6a\"}, {\"id\": \"evony_the_kings_return\", \"name\": \"Evony The King's Return\", \"package\": \"com.topgamesinc.evony\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udff0\"}, {\"id\": \"animals__coins\", \"name\": \"Animals & Coins\", \"package\": \"com.innplaylabs.animalkingdomraid\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83d\udc3e\"}, {\"id\": \"mobile_legends\", \"name\": \"Mobile Legends\", \"package\": \"com.mobile.legends.usa\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\u2694\ufe0f\"}, {\"id\": \"zenless_zone_zero\", \"name\": \"Zenless Zone Zero\", \"package\": \"com.HoYoverse.Nap\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\u26a1\"}, {\"id\": \"eight_ball_pool\", \"name\": \"8 Ball Pool\", \"package\": \"com.miniclip.eightballpool\", \"achievements_count\": 5, \"points_cost\": 1.0, \"icon\": \"\ud83c\udfb1\"}, {\"id\": \"fruit_ninja\", \"name\": \"Fruit Ninja\u00ae\", \"package\": \"com.halfbrick.fruitninjafree\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf49\"}, {\"id\": \"raid_shadow\", \"name\": \"RAID Shadow\", \"package\": \"com.plarium.raidlegends\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83d\udde1\ufe0f\"}, {\"id\": \"farm_heroes_sega\", \"name\": \"Farm Heroes Sega\", \"package\": \"com.king.farmheroessaga\", \"achievements_count\": 4, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf53\"}, {\"id\": \"dice_dream\", \"name\": \"Dice Dream\u2122\", \"package\": \"com.superplaystudios.dicedreams\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udfb2\"}, {\"id\": \"pokmon_tcg_pocket\", \"name\": \"Pok\u00e9mon TCG Pocket\", \"package\": \"jp.pokemon.pokemontcgp\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udccf\"}, {\"id\": \"matchington_mansion\", \"name\": \"Matchington Mansion\", \"package\": \"com.matchington.mansion\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udfe1\"}, {\"id\": \"pokmon_masters_ex\", \"name\": \"Pok\u00e9mon Masters EX\", \"package\": \"com.dena.a12026418\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\u26a1\"}, {\"id\": \"rise_of_castles\", \"name\": \"Rise of Castles\", \"package\": \"com.im30.ROE.gp\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83c\udff0\"}, {\"id\": \"jurassic_world\", \"name\": \"Jurassic World\u2122\", \"package\": \"com.ludia.jurassicworld\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83e\udd96\"}, {\"id\": \"triple_match_3d\", \"name\": \"Triple Match 3D\", \"package\": \"com.master.triple3d.find\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\ud83e\udde9\"}, {\"id\": \"whiteout_survival\", \"name\": \"Whiteout Survival\", \"package\": \"com.gof.global\", \"achievements_count\": 2, \"points_cost\": 1.0, \"icon\": \"\u2744\ufe0f\"}, {\"id\": \"marvel_contest\", \"name\": \"Marvel Contest\", \"package\": \"com.kabam.marvelbattle\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83e\uddb8\"}, {\"id\": \"carrom_pool\", \"name\": \"Carrom Pool\", \"package\": \"com.miniclip.carrom\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\u26aa\"}, {\"id\": \"food_hunt\", \"name\": \"Food Hunt\", \"package\": \"com.vigafun.funfinity.foodhunt\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf54\"}, {\"id\": \"arknights_endfield\", \"name\": \"Arknights Endfield\", \"package\": \"com.gryphline.endfield.gp\", \"achievements_count\": 1, \"points_cost\": 1.0, \"icon\": \"\ud83d\ude80\"}, {\"id\": \"gardenscapes\", \"name\": \"Gardenscapes\", \"package\": \"com.playrix.gardenscapes\", \"achievements_count\": 3, \"points_cost\": 1.0, \"icon\": \"\ud83c\udf38\"}]")

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY, value TEXT NOT NULL)""")
        con.execute("""CREATE TABLE IF NOT EXISTS accounts (email TEXT PRIMARY KEY, created_at TEXT NOT NULL)""")
        con.execute("""CREATE TABLE IF NOT EXISTS unlocked (id INTEGER PRIMARY KEY AUTOINCREMENT, box_id TEXT, box_name TEXT, created_at TEXT)""")
        con.execute("""CREATE TABLE IF NOT EXISTS claims (day TEXT PRIMARY KEY, kind TEXT NOT NULL)""")
        con.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('points','999999999999')")
        con.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('unlimited','1')")
        con.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('total_unlocked','0')")
        con.execute("INSERT OR IGNORE INTO settings(key,value) VALUES('weekly_seconds','604800')")

def get_setting(con, key, default="0"):
    row = con.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
    return row["value"] if row else default

def set_setting(con, key, value):
    con.execute("INSERT INTO settings(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, str(value)))

def current_points(con):
    return 999999999999 if get_setting(con, "unlimited") == "1" else int(float(get_setting(con, "points", "0")))

def response_user(con):
    return {
        "user_id": "local-owner",
        "custom_name": "Quest Google",
        "full_name": "Quest Google",
        "username": "local",
        "points": current_points(con),
        "total_unlocked": int(get_setting(con, "total_unlocked", "0")),
        "session_token": "local-device-session",
        "sig_key": "local-device-signature"
    }

@app.get("/")
def index():
    return send_from_directory(STATIC, "index.html")

@app.get("/health")
def health():
    return jsonify(status="ok", mode="local", message="Quest Google local server is running")

@app.get("/api/app/status")
def app_status():
    return jsonify(status="ok", server_time=int(time.time()), cloud_login_enabled=False,
                   default_box_price=1, app_weekly_fee=1, boxes_version=1)

@app.get("/api/boxes/all")
def boxes_all():
    return jsonify(status="ok", boxes=BOXES, default_box_price=1, app_weekly_fee=1,
                   app_box_discount={"enabled":False}, app_weekly_discount={"enabled":False},
                   boxes_version=1)

@app.get("/api/app/me")
def app_me():
    with db() as con:
        u = response_user(con)
    return jsonify(status="ok", **{k:v for k,v in u.items() if k not in ("session_token","sig_key")})

@app.get("/api/accounts")
def accounts():
    with db() as con:
        rows = con.execute("SELECT email FROM accounts ORDER BY created_at").fetchall()
    return jsonify(status="ok", accounts=[{"email":r["email"]} for r in rows])

@app.post("/api/accounts")
def add_account():
    data=request.get_json(silent=True) or {}
    email=(data.get("email") or "").strip().lower()
    if "@" not in email or "." not in email:
        return jsonify(status="error", message="أدخل بريدًا صحيحًا"), 400
    with db() as con:
        con.execute("INSERT OR IGNORE INTO accounts(email,created_at) VALUES(?,?)",(email,datetime.datetime.now().isoformat()))
    return jsonify(status="ok", message="تم حفظ الحساب محليًا")

@app.post("/api/accounts/delete")
def delete_account():
    data=request.get_json(silent=True) or {}
    with db() as con:
        con.execute("DELETE FROM accounts WHERE email=?",((data.get("email") or "").strip().lower(),))
    return jsonify(status="ok")

@app.get("/api/weekly/status")
def weekly_status():
    with db() as con:
        seconds=int(get_setting(con,"weekly_seconds","604800"))
    return jsonify(status="ok", total_seconds=seconds, claim_fee=0, free_for_admin=True,
                   weekly_discount={"enabled":False})

@app.post("/api/weekly/claim")
def weekly_claim():
    return jsonify(status="failed", message="استلام الجوائز الأسبوعية الحقيقية يتطلب مزود الخدمة الأصلي. السيرفر المحلي لا يصدر نقاط Google Play.")

@app.get("/api/daily/status")
def daily_status():
    today=datetime.date.today().isoformat()
    with db() as con:
        claimed=con.execute("SELECT 1 FROM claims WHERE day=? AND kind='daily'",(today,)).fetchone() is not None
    return jsonify(status="ok", streak=1, already_claimed=claimed, can_claim=not claimed, next_reward=0.25)

@app.post("/api/daily/claim")
def daily_claim():
    today=datetime.date.today().isoformat()
    with db() as con:
        exists=con.execute("SELECT 1 FROM claims WHERE day=? AND kind='daily'",(today,)).fetchone()
        if exists: return jsonify(status="error", message="تم استلام المكافأة المحلية اليوم بالفعل")
        con.execute("INSERT INTO claims(day,kind) VALUES(?, 'daily')",(today,))
        if get_setting(con,"unlimited") != "1":
            pts=float(get_setting(con,"points","0"))+0.25
            set_setting(con,"points",pts)
        pts=current_points(con)
    return jsonify(status="success", message="تمت إضافة المكافأة التجريبية إلى الرصيد المحلي", new_points=pts)

@app.post("/api/boxes/unlock")
def unlock_box():
    data=request.get_json(silent=True) or {}
    box_id=str(data.get("box_id",""))
    box=next((b for b in BOXES if str(b["id"])==box_id),None)
    if not box: return jsonify(status="error",message="الصندوق غير موجود"),404
    with db() as con:
        con.execute("INSERT INTO unlocked(box_id,box_name,created_at) VALUES(?,?,?)",
                    (box_id,box.get("name",box_id),datetime.datetime.now().isoformat()))
        set_setting(con,"total_unlocked",int(get_setting(con,"total_unlocked","0"))+1)
    # This is a local preview action only; it does not claim real Google Play achievements.
    job_id=uuid.uuid4().hex
    return jsonify(status="ok", job_id=job_id, message="تم تسجيل فتح الصندوق محليًا")

@app.post("/api/auto/scan")
@app.post("/api/auto/unlock")
def blocked_automation():
    return jsonify(status="error", message="الفحص والتنفيذ الآلي لمهام Google Play غير متاح في السيرفر المحلي. استخدم المهام الرسمية داخل حسابك."), 403

@app.get("/api/jobs/<job_id>")
def job_status(job_id):
    return jsonify(status="completed", progress=100, message="اكتملت العملية المحلية", result={"status":"ok","local":True})

@app.get("/api/channels/list")
def channels_list():
    return jsonify(status="ok", channels=[])

@app.post("/api/channels/verify")
def channels_verify():
    return jsonify(status="error", message="تم تعطيل ربط القنوات في النسخة المحلية"), 410

@app.post("/api/promo/redeem")
def promo_redeem():
    return jsonify(status="error", message="أكواد الهدايا الخارجية غير متاحة في السيرفر المحلي. يمكن للإدارة تعديل الرصيد مباشرة."), 400

@app.get("/api/offerwall/url")
def offerwall_url():
    return jsonify(status="unavailable", title="العروض الخارجية", message="يلزم ربط حساب مزود العروض الأصلي ومفاتيح API الخاصة به.")

def admin_authorized(data=None):
    data = data or {}
    supplied = request.args.get("pin", "") or data.get("pin", "")
    return str(supplied).strip() == ADMIN_PIN

@app.get("/api/admin/state")
def admin_state():
    if not admin_authorized():
        return jsonify(status="error", message="رمز الإدارة غير صحيح"), 403
    with db() as con:
        return jsonify(status="ok", points=int(float(get_setting(con,"points","0"))),
                       unlimited=get_setting(con,"unlimited")=="1")

@app.get("/api/admin/accounts")
def admin_accounts():
    if not admin_authorized():
        return jsonify(status="error", message="رمز الإدارة غير صحيح"), 403
    with db() as con:
        rows = con.execute("SELECT email, created_at FROM accounts ORDER BY created_at").fetchall()
    return jsonify(status="ok", accounts=[{"email":r["email"], "created_at":r["created_at"]} for r in rows])

@app.post("/api/admin/accounts/delete")
def admin_delete_account():
    data = request.get_json(silent=True) or {}
    if not admin_authorized(data):
        return jsonify(status="error", message="رمز الإدارة غير صحيح"), 403
    email = (data.get("email") or "").strip().lower()
    if not email:
        return jsonify(status="error", message="الحساب غير محدد"), 400
    with db() as con:
        cur = con.execute("DELETE FROM accounts WHERE email=?", (email,))
    return jsonify(status="ok", deleted=cur.rowcount)

@app.post("/api/admin/points")
def admin_points():
    data=request.get_json(silent=True) or {}
    if str(data.get("pin","")) != ADMIN_PIN:
        return jsonify(status="error",message="رمز الإدارة غير صحيح"),403
    points=data.get("points",0)
    try:
        points=max(0,int(float(points)))
    except Exception:
        return jsonify(status="error",message="قيمة النقاط غير صحيحة"),400
    unlimited=bool(data.get("unlimited"))
    with db() as con:
        set_setting(con,"points",points)
        set_setting(con,"unlimited","1" if unlimited else "0")
    return jsonify(status="ok", points=(999999999999 if unlimited else points), unlimited=unlimited)

@app.post("/api/auth/logout")
@app.post("/api/auth/logout_all")
def local_logout():
    return jsonify(status="ok")

@app.get("/api/app/version")
def app_version():
    return jsonify(update_available=False)

init_db()

if __name__ == "__main__":
    # Localhost only: the server is reachable from this Android device, not the public internet.
    app.run(host="127.0.0.1", port=8765, debug=False)
