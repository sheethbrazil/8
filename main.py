import os
import re
import json
import time
import asyncio
from datetime import timedelta

import discord
from discord.ext import commands
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

# =========================================================
# GENERAL CONFIG
# =========================================================
GUILD_ID = 1407568064987533473

PANEL_CHANNEL_ID = 1471983685703176376
WELCOME_CHANNEL_ID = 1429240464720134288
CHAT_CHANNEL_ID = 1471529008100282519
RULES_CHANNEL_ID = 1429240462014943243
SUPPORT_CHANNEL_ID = 1468769718029779146
SUGGESTIONS_CHANNEL_ID = 1429240482583678998
TICKET_REQUEST_LOG_CHANNEL_ID = 1471981262351634474
TICKET_CLOSE_LOG_CHANNEL_ID = 1488204071616647258
LEVEL_ANNOUNCE_CHANNEL_ID = 1488978455776333895
JAIL_CHANNEL_ID = 1472845204666056774
STAFF_APPLY_CHANNEL_ID = 1490081954656288990
KICK_APPLY_CHANNEL_ID = 1490082219040178178

AUTO_THREAD_CHANNEL_IDS = [1487508885513179378, 1104918419121385533]
AUTO_REACTION_EMOJIS = [
    1488247009847808162,
    1458216548899618898,
    1458212400678440992
]

SERVER_DEVELOPER_ROLE_ID = 1470864946811113647
FOUNDER_ROLE_ID = 1466102368356798801
ADMINISTRATOR_ROLE_ID = 1488194280710344776
HIGH_ADMIN_ROLE_ID = 1479205207689920625
MID_ADMIN_ROLE_ID = 1484221403711541432
MODERATOR_ROLE_ID = 1482227493909037076
JUNIOR_ADMIN_ROLE_ID = 1482227629720342670
SUPPORT_ROLE_ID = 1477411291856638044
GIRL_SUPPORT_ROLE_ID = 1488192711566561300
KICK_MOD_ROLE_ID = 1485896155144392814

GENERAL_ROLE_ID = 1427783336696217791
KICK_VISITORS_ROLE_ID = 1429240282729152524
SERVER_SUPPORTER_ROLE_ID = 1417912343626514522
VIP_ROLE_ID = 1482230783501537362

JAIL_ROLE_ID = 1473371387136577668
APPLICATION_ACCEPT_ROLE_ID = 1482227629720342670
OWNER_USER_ID = 1240321290410397717

LEVEL_ROLE_RANGES = {
    (1, 49): 1488950677672820976,
    (50, 149): 1488951219060867103,
    (150, 299): 1488951358005706913,
    (300, 499): 1488952288038093100,
    (500, 699): 1488952584772522024,
    (700, 899): 1488952786866540604,
    (900, 1000): 1488952921021223105,
}

PANEL_IMAGE_URL = "https://i.postimg.cc/0Nw4BvMv/tsmym-bdwn-%CA%BFnwan.png"
RULES_IMAGE_URL = "https://i.postimg.cc/ZYcMgVRy/hl-ant-mtakd-mn-fth-altdhkrt.png"
SUCCESS_IMAGE_URL = "https://i.postimg.cc/GhvHd8WV/copyright-success.png"
WAIT_IMAGE_URL = "https://i.postimg.cc/ZqGGbntC/copyright-wait.png"
FAIL_IMAGE_URL = "https://i.postimg.cc/SRdN551G/copyright-fail.png"
APPLY_IMAGE_URL = "https://i.postimg.cc/02qv2GXh/altqdym.png"

SOCIAL_TEXT = """🌐 **وسائل التواصل الاجتماعي**

<:kick:1471977584433823934> **[Kick](https://kick.com/turkixg1-b7)**
<:twitter:1471977160884355145> **[Twitter](https://x.com/turki_m18)**
<:instagram:1471977324059689062> **[Instagram](https://www.instagram.com/turkixg1_b7?igsh=Y3ZlazN4a3B4eG40)**
<:whatsapp:1471977202642845726> **[WhatsApp](https://whatsapp.com/channel/0029VbBbXRz5fM5bQJk4fR2i)**
<:tiktok:1471977399083077672> **[TikTok](https://www.tiktok.com/@turkixg0?is_from_webapp=1&sender_device=pc)**"""

INFO_FULL_TEXT = """🌟 **دليل أقسام السيرفر** 🌟

👋 الترحيب: <#1429240464720134288>
💬 الشات العام: <#1471529008100282519>
📜 القوانين: <#1429240462014943243>
💡 الاقتراحات: <#1429240482583678998>
🛠️ الدعم: <#1468769718029779146>
⭐ اللفلات: <#1488978455776333895>"""

NEW_TEXT = """🍀 **New**

هذا القسم يساعدك تبدأ بالسيرفر.

إذا عندك مشكلة أو استفسار توجه إلى <#1468769718029779146>."""

SERVER_RULES_TEXT = """**📜 قوانين السيرفر**

احترام جميع الأعضاء والآراء
يمنع النشر بأي شكل
يمنع السب والتحريض على المشاكل
يمنع مضايقة الآخرين حتى لو كان مزاحًا
يمنع استخدام البلقين منعًا باتًا
يمنع نشر التحذيرات أو محتوى تذاكر الدعم
عدم إزعاج الإدارة إلا للضرورة
يمنع المواضيع الخارجة عن حدود الآداب العامة
يمنع طلب الرتب أو التلميح لذلك
يمنع طلب المال أو أي شيء مماثل
يمنع التطرق للسياسة أو الدين أو العنصرية
يمنع وضع صورة أو اسم غير لائق
يمنع الحرق إلا البثوث
لكل شات وظيفة مخصصة
يمنع إعطاء حسابك لأشخاص آخرين
يمنع البيع والشراء والترويج بجميع أنواعه
يمنع السبام بكل أشكاله

إذا عندك مشكلة توجه للدعم الفني."""

PUBLIC_CHAT_RULES_TEXT = """**🗨️ قوانين الشات العام**

الحد المسموح للإيموجيات 15 فقط
الحد المسموح للمنشن 10 فقط
الحد المسموح بالحروف 350
ممنوع مواضيع الحب
يمنع منشن الإدارة العليا
مسموح العربية والإنجليزية فقط
يمنع فتح مواضيع مشكوك فيها
يمنع تشويه منظر الشات
يمنع انتحال شغل الإدارة"""

EVENT_CHAT_RULES_TEXT = """**🎉 قوانين شات الفعاليات**

عدم الاحتجاج أو المظاهرات
عدم التحالف بجميع أشكاله
يمنع الكراهية بجميع أشكالها
يمنع الحقد الطويل"""

ROLES_INFO_TEXT = """## 👑 Owner
<@1240321290410397717>
صاحب السيرفر وله التحكم الكامل في كل شيء

## 🏆 High Management
<@&1470864946811113647>
مسؤول عن السيرفر كامل والبوتات وجميع أعضاء الإدارة

<@&1488194280710344776>
رتبة إدارية عليا مخصصة للإدارة الأساسية

<@&1466102368356798801>
أقوى رتبة إدارية ولديه جميع الصلاحيات

## 👨‍💼 Staff Roles
<@&1479205207689920625>
إداري عالي ولديه صلاحيات قوية جدًا

<@&1484221403711541432>
إداري متوسط ولديه صلاحيات قوية

<@&1482227493909037076>
إداري ذو خبرة وصلاحيات متقدمة

<@&1482227629720342670>
إداري مبتدئ في بداية مسيرته

<@&1477411291856638044>
إدارة خاصة للرجال مسؤولة عن مساعدة الأعضاء

<@&1488192711566561300>
إدارة خاصة للبنات مسؤولة عن المساعدة

<@&1485896155144392814>
مود في بثوث كيك ومسؤول عن تنظيم الشات

## 🧩 General Roles
<@&1427783336696217791>
رتبة عامة تُعطى لجميع الأعضاء

<@&1429240282729152524>
رتبة للأعضاء القادمين من بثوث كيك

<@&1417912343626514522>
رتبة لداعمي السيرفر بالبوست ولهم مزايا خاصة

<@&1482230783501537362>
رتبة VIP لأشخاص مميزين أو من طرف تركي"""

LEVEL_ROLES_INFO_TEXT = """🌱 <@&1488950677672820976>
LVL │ 1 → 49
بداية النشاط للأعضاء الجدد

🔥 <@&1488951219060867103>
LVL │ 50 → 149
ينضم إلى مجتمع المتميزين ويتضمن البوسترز، الاستريمرز، والأعضاء المميزين

⚡ <@&1488951358005706913>
LVL │ 150 → 299
عضو محترف ونشيط بشكل كبير

💎 <@&1488952288038093100>
LVL │ 300 → 499
نشاط عالي وتفاعل قوي داخل السيرفر

👑 <@&1488952584772522024>
LVL │ 500 → 699
عضو مميز وحضوره قوي جدًا

🗡️ <@&1488952786866540604>
LVL │ 700 → 899
من الأعضاء النادرين شديدي النشاط

🧪 <@&1488952921021223105>
LVL │ 900 → 1000
أعلى مستوى وأقوى نشاط في السيرفر 🔥"""

STAFF_APPLY_TERMS = """# الاستبيان

**الاستبيان | التقديم على الإدارة**

تفاعلك كتابياً وصوتياً بشكل جيد ، وتفاعلك المستمر في الشات
سجلك خالي من المشاكل
بعض الملاحظات
في حال انقبلت بتجي لك الرتب الإدارية إلى أنت مقدم لها وفي حال رفضك ما بتجي الرتبة ولا يتم إخبارك
يمنع طلب القبول من الإدارة المسؤولة في حال الطلب سوف تتعرض للعقوبات
عدم قبولك في المرة الأولى لا يعني أنه لا تستطيع إعادة المحاولة
تستطيع التقديم في أي وقت إذا كنت تستوفي الشروط
في حال ما عندك خبرة بيتم تعليمك بشكل كامل
التفاعل كتابياً يرفع من نسبة قبولك"""

KICK_APPLY_TERMS = """# الاستبيان

**الاستبيان | التقديم على كيك ستاف**

تفاعلك كتابياً بشكل جيد ، وتفاعلك المستمر في شات كيك
سجلك خالي من المشاكل
بعض الملاحظات
في حال انقبلت بتجي لك الرتبة كيك ستاف إلى أنت مقدم لها وفي حال رفضك ما بتجي الرتبة ولا يتم إخبارك
يمنع طلب القبول من الإدارة المسؤولة في حال الطلب سوف تتعرض للعقوبات
عدم قبولك في المرة الأولى لا يعني أنه لا تستطيع إعادة المحاولة
تستطيع التقديم في أي وقت إذا كنت تستوفي الشروط
في حال ما عندك خبرة بيتم تعليمك بشكل كامل
لفل 20 كتابياً يرفع من نسبة قبولك"""

MANAGEMENT_ROLE_IDS = {
    FOUNDER_ROLE_ID,
    ADMINISTRATOR_ROLE_ID,
    HIGH_ADMIN_ROLE_ID,
    MID_ADMIN_ROLE_ID,
    MODERATOR_ROLE_ID,
    JUNIOR_ADMIN_ROLE_ID,
    SUPPORT_ROLE_ID,
    GIRL_SUPPORT_ROLE_ID,
}

SAY_ALLOWED_ROLE_IDS = {FOUNDER_ROLE_ID, ADMINISTRATOR_ROLE_ID}

SUPPORT_ROLE_SET = {
    SUPPORT_ROLE_ID, GIRL_SUPPORT_ROLE_ID, JUNIOR_ADMIN_ROLE_ID,
    MODERATOR_ROLE_ID, MID_ADMIN_ROLE_ID, HIGH_ADMIN_ROLE_ID,
    ADMINISTRATOR_ROLE_ID, FOUNDER_ROLE_ID, SERVER_DEVELOPER_ROLE_ID
}

NORMAL_MEMBER_EXCLUDED_ROLE_IDS = {
    FOUNDER_ROLE_ID, ADMINISTRATOR_ROLE_ID, HIGH_ADMIN_ROLE_ID,
    MID_ADMIN_ROLE_ID, MODERATOR_ROLE_ID, JUNIOR_ADMIN_ROLE_ID,
    SUPPORT_ROLE_ID, GIRL_SUPPORT_ROLE_ID, KICK_MOD_ROLE_ID,
    SERVER_DEVELOPER_ROLE_ID
}

intents = discord.Intents.all()

# =========================================================
# JSON DB
# =========================================================
def ensure_file(name: str, default):
    if not os.path.exists(name):
        with open(name, "w", encoding="utf-8") as f:
            json.dump(default, f, ensure_ascii=False, indent=4)

def load_json(name: str, default):
    ensure_file(name, default)
    try:
        with open(name, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default

def save_json(name: str, data):
    with open(name, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

for fname, default in {
    "tickets.json": {},
    "suggestions.json": {},
    "applications.json": {},
    "levels.json": {},
    "warnings.json": {},
    "message_counts.json": {},
    "jail_roles.json": {},
    "message_cooldowns.json": {}
}.items():
    ensure_file(fname, default)

# =========================================================
# BOT
# =========================================================
class TurkiBot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)
        self.panel_sent_this_boot = False
        self.staff_apply_cache = {}

    async def setup_hook(self):
        self.add_view(MainPanelView())
        self.add_view(ApplyEntryView())
        self.add_view(StaffTermsView())
        self.add_view(KickTermsView())
        self.add_view(ApplicationReviewView())
        self.add_view(TicketPanelView())
        self.add_view(TicketTypeSelectView())
        self.add_view(TicketActionView())
        self.add_view(RatingView())
        self.add_view(SuggestionButtons())

        guild = discord.Object(id=GUILD_ID)
        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild=guild)

bot = TurkiBot()

# =========================================================
# HELPERS
# =========================================================
def has_any_role(member: discord.Member, role_ids: set[int]) -> bool:
    return any(role.id in role_ids for role in member.roles)

def get_level_from_xp(xp: int) -> int:
    return xp // 100

def get_level_role_id(level: int):
    for (low, high), role_id in LEVEL_ROLE_RANGES.items():
        if low <= level <= high:
            return role_id
    return None

async def assign_level_role(member: discord.Member, new_level: int):
    target_role_id = get_level_role_id(new_level)
    if not target_role_id:
        return None

    guild = member.guild
    target_role = guild.get_role(target_role_id)
    if not target_role:
        return None

    removable_roles = []
    for role_id in LEVEL_ROLE_RANGES.values():
        role = guild.get_role(role_id)
        if role and role in member.roles and role.id != target_role_id:
            removable_roles.append(role)

    try:
        if removable_roles:
            await member.remove_roles(*removable_roles, reason="Level role update")
        if target_role not in member.roles:
            await member.add_roles(target_role, reason="Level role update")
        return target_role
    except Exception:
        return None

def build_embed(title: str, description: str, image: str | None = None, color=discord.Color.blurple()):
    embed = discord.Embed(title=title, description=description, color=color)
    if image:
        embed.set_image(url=image)
    return embed

async def safe_dm(user: discord.User | discord.Member, embed=None, content=None, view=None):
    try:
        await user.send(content=content, embed=embed, view=view)
    except Exception:
        pass

def safe_channel_name(text: str) -> str:
    text = text.lower().strip().replace(" ", "-")
    text = re.sub(r"[^a-zA-Z0-9\-_]", "", text)
    return text[:90] or "ticket"

def ticket_permissions(guild: discord.Guild, opener: discord.Member, role_id: int):
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(view_channel=False),
        opener: discord.PermissionOverwrite(
            view_channel=True, send_messages=True, read_message_history=True, attach_files=True, embed_links=True
        ),
        guild.me: discord.PermissionOverwrite(
            view_channel=True, send_messages=True, manage_channels=True, read_message_history=True, manage_messages=True
        )
    }
    role = guild.get_role(role_id)
    if role:
        overwrites[role] = discord.PermissionOverwrite(
            view_channel=True, send_messages=True, read_message_history=True, manage_messages=True
        )
    return overwrites

async def create_or_send_panels():
    if bot.panel_sent_this_boot:
        return

    guild = bot.get_guild(GUILD_ID)
    if guild is None:
        return

    channel = guild.get_channel(PANEL_CHANNEL_ID)
    if channel is None:
        return

    try:
        async for msg in channel.history(limit=50):
            if msg.author.id == bot.user.id and msg.components:
                try:
                    await msg.delete()
                except Exception:
                    pass
    except Exception as e:
        print(f"cleanup error: {e}")

    main_embed = build_embed(
        "Turki Community Panel",
        "مرحبًا بك 👋\n\nاختر من الأزرار بالأسفل لعرض القوانين، المعلومات، السوشال ميديا، الرتب، ورتب اللفلات، والتقديم.\n\n⚠️ ممنوع منشن تركي أو أي ستريمر/صانع محتوى.",
        PANEL_IMAGE_URL
    )

    ticket_embed = build_embed(
        "Ticket Panel",
        "اضغط من الأسفل لفتح تذكرة أو قراءة بعض المعلومات.",
        WAIT_IMAGE_URL
    )

    await channel.send(embed=main_embed, view=MainPanelView())
    await channel.send(embed=ticket_embed, view=TicketPanelView())
    bot.panel_sent_this_boot = True

def is_normal_member(member: discord.Member) -> bool:
    if member.bot:
        return False
    return not has_any_role(member, NORMAL_MEMBER_EXCLUDED_ROLE_IDS)

def is_support_member(member: discord.Member) -> bool:
    return has_any_role(member, SUPPORT_ROLE_SET)

# =========================================================
# APPLY SYSTEM
# =========================================================
class StaffApplyModalPart1(discord.ui.Modal, title="Staff Apply - Part 1"):
    name = discord.ui.TextInput(label="الاسم", max_length=100)
    age = discord.ui.TextInput(label="العمر", max_length=30)
    activity = discord.ui.TextInput(label="مدة تفاعلك؟", style=discord.TextStyle.paragraph, max_length=300)
    mic = discord.ui.TextInput(label="هل لديك تفاعل صوتي (مايك)؟", max_length=100)
    servers = discord.ui.TextInput(label="اذكر سيرفرات كنت إداري فيها", style=discord.TextStyle.paragraph, max_length=400, required=False)

    async def on_submit(self, interaction: discord.Interaction):
        bot.staff_apply_cache[str(interaction.user.id)] = {
            "الاسم": str(self.name),
            "العمر": str(self.age),
            "مدة تفاعلك؟": str(self.activity),
            "هل لديك تفاعل صوتي (مايك)؟": str(self.mic),
            "اذكر سيرفرات كنت إداري فيها": str(self.servers)
        }
        await interaction.response.send_modal(StaffApplyModalPart2())

class StaffApplyModalPart2(discord.ui.Modal, title="Staff Apply - Part 2"):
    why = discord.ui.TextInput(label="ليش نختارك للإدارة؟", style=discord.TextStyle.paragraph, max_length=500)
    before = discord.ui.TextInput(label="هل كنت إداري سابق معنا؟", style=discord.TextStyle.paragraph, max_length=300)

    async def on_submit(self, interaction: discord.Interaction):
        cache = bot.staff_apply_cache.get(str(interaction.user.id), {})
        cache["ليش نختارك للإدارة؟"] = str(self.why)
        cache["هل كنت إداري سابق معنا؟"] = str(self.before)
        await send_application(interaction, cache, "staff")

class KickApplyModal(discord.ui.Modal, title="Kick Apply"):
    q1 = discord.ui.TextInput(label="الاسم والعمر؟", max_length=120)
    q2 = discord.ui.TextInput(label="كيف تعرفت على تركي؟", style=discord.TextStyle.paragraph, max_length=350)
    q3 = discord.ui.TextInput(label="ما مدى متابعتك للبثوث؟", style=discord.TextStyle.paragraph, max_length=350)
    q4 = discord.ui.TextInput(label="مدة تفاعلك؟", style=discord.TextStyle.paragraph, max_length=350)
    q5 = discord.ui.TextInput(label="هل لديك خبرة في الإدارة؟", style=discord.TextStyle.paragraph, max_length=350)

    async def on_submit(self, interaction: discord.Interaction):
        answers = {
            "الاسم والعمر؟": str(self.q1),
            "كيف تعرفت على تركي؟": str(self.q2),
            "ما مدى متابعتك للبثوث؟": str(self.q3),
            "مدة تفاعلك؟": str(self.q4),
            "هل لديك خبرة في الإدارة؟": str(self.q5)
        }
        await send_application(interaction, answers, "kick")

async def send_application(interaction: discord.Interaction, answers: dict, app_type: str):
    channel_id = STAFF_APPLY_CHANNEL_ID if app_type == "staff" else KICK_APPLY_CHANNEL_ID
    channel = interaction.guild.get_channel(channel_id)
    if not channel:
        return await interaction.response.send_message("تعذر العثور على روم التقديم.", ephemeral=True)

    desc = "\n".join([f"**{k}**\n{v}\n" for k, v in answers.items()])
    embed = discord.Embed(
        title="طلب تقديم جديد",
        description=f"**المتقدم:** {interaction.user.mention}\n**النوع:** {app_type}\n\n{desc}",
        color=discord.Color.orange()
    )
    embed.set_thumbnail(url=interaction.user.display_avatar.url)
    embed.set_image(url=WAIT_IMAGE_URL)

    msg = await channel.send(embed=embed, view=ApplicationReviewView())
    apps = load_json("applications.json", {})
    apps[str(msg.id)] = {
        "user_id": interaction.user.id,
        "type": app_type,
        "answers": answers,
        "status": "pending",
        "created_at": int(time.time())
    }
    save_json("applications.json", apps)

    ok = build_embed("تم الإرسال", "تم إرسال تقديمك بنجاح.", SUCCESS_IMAGE_URL, discord.Color.green())
    if interaction.response.is_done():
        await interaction.followup.send(embed=ok, ephemeral=True)
    else:
        await interaction.response.send_message(embed=ok, ephemeral=True)

class ReasonModal(discord.ui.Modal):
    def __init__(self, title_text: str, action_type: str, message_id: int):
        super().__init__(title=title_text)
        self.action_type = action_type
        self.message_id = message_id
        self.reason = discord.ui.TextInput(label="السبب", style=discord.TextStyle.paragraph, max_length=500)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        await handle_application_review(interaction, self.message_id, self.action_type, str(self.reason))

# =========================================================
# TICKET SYSTEM
# =========================================================
class TicketReasonModal(discord.ui.Modal, title="سبب التذكرة"):
    def __init__(self, ticket_type: str):
        super().__init__()
        self.ticket_type = ticket_type
        self.reason = discord.ui.TextInput(label="اكتب السبب", style=discord.TextStyle.paragraph, max_length=500)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        tickets = load_json("tickets.json", {})

        for _, data in tickets.items():
            if data.get("opener_id") == interaction.user.id and data.get("status") == "open":
                return await interaction.response.send_message("عندك تذكرة مفتوحة بالفعل.", ephemeral=True)

        role_map = {
            "support": SUPPORT_ROLE_ID,
            "girl": GIRL_SUPPORT_ROLE_ID,
            "administrator": ADMINISTRATOR_ROLE_ID
        }
        role_id = role_map[self.ticket_type]

        category = interaction.channel.category if isinstance(interaction.channel, discord.TextChannel) else None
        channel_name = safe_channel_name(f"{self.ticket_type}-{interaction.user.name}")

        try:
            ticket_channel = await interaction.guild.create_text_channel(
                name=channel_name,
                category=category,
                overwrites=ticket_permissions(interaction.guild, interaction.user, role_id),
                reason=f"Ticket opened by {interaction.user}"
            )
        except Exception as e:
            return await interaction.response.send_message(f"تعذر إنشاء التذكرة: {e}", ephemeral=True)

        role = interaction.guild.get_role(role_id)
        waiting_embed = build_embed("Ticket Opened", "تم إنشاء التذكرة، الرجاء الانتظار.", WAIT_IMAGE_URL)
        reason_embed = build_embed("Reason", f"**النوع:** {self.ticket_type}\n**السبب:**\n{self.reason}")

        panel_msg = await ticket_channel.send(
            content=f"{interaction.user.mention} {role.mention if role else ''}",
            embed=waiting_embed,
            view=TicketActionView()
        )
        await ticket_channel.send(embed=reason_embed)

        log_channel = interaction.guild.get_channel(TICKET_REQUEST_LOG_CHANNEL_ID)
        if log_channel:
            log_embed = build_embed(
                "Ticket Request Log",
                f"**العضو:** {interaction.user.mention}\n**النوع:** {self.ticket_type}\n**الروم:** {ticket_channel.mention}\n**السبب:** {self.reason}"
            )
            await log_channel.send(embed=log_embed)

        tickets[str(ticket_channel.id)] = {
            "opener_id": interaction.user.id,
            "type": self.ticket_type,
            "reason": str(self.reason),
            "status": "open",
            "claimed_by": None,
            "created_at": int(time.time()),
            "panel_message_id": panel_msg.id
        }
        save_json("tickets.json", tickets)

        ok = build_embed("تم", f"تم فتح تذكرتك: {ticket_channel.mention}", SUCCESS_IMAGE_URL, discord.Color.green())
        await interaction.response.send_message(embed=ok, ephemeral=True)

# =========================================================
# VIEWS
# =========================================================
class BaseSafeView(discord.ui.View):
    async def on_error(self, interaction: discord.Interaction, error: Exception, item):
        print(f"View error in {self.__class__.__name__}: {error}")
        try:
            if not interaction.response.is_done():
                await interaction.response.send_message("صار خطأ غير متوقع.", ephemeral=True)
        except Exception:
            pass

class MainPanelView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Server Rules", style=discord.ButtonStyle.primary, custom_id="panel_rules")
    async def rules_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("Server Rules", f"{SERVER_RULES_TEXT}\n\n{PUBLIC_CHAT_RULES_TEXT}\n\n{EVENT_CHAT_RULES_TEXT}", RULES_IMAGE_URL)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="Read Information", style=discord.ButtonStyle.secondary, custom_id="panel_info")
    async def info_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("Information", INFO_FULL_TEXT)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="Social Media", style=discord.ButtonStyle.success, custom_id="panel_social")
    async def social_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("Social Media", SOCIAL_TEXT)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="New", style=discord.ButtonStyle.secondary, custom_id="panel_new")
    async def new_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("New", NEW_TEXT)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="Roles Information", style=discord.ButtonStyle.primary, custom_id="panel_roles")
    async def roles_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("Roles Information", ROLES_INFO_TEXT)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="Level Roles", style=discord.ButtonStyle.primary, custom_id="panel_level_roles")
    async def level_roles_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("Level Roles", LEVEL_ROLES_INFO_TEXT)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    @discord.ui.button(label="Apply", style=discord.ButtonStyle.success, custom_id="panel_apply")
    async def apply_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("التقديم", "# التقديم", APPLY_IMAGE_URL)
        await interaction.response.send_message(embed=embed, view=ApplyEntryView(), ephemeral=True)

class ApplyEntryView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Staff Apply", style=discord.ButtonStyle.primary, custom_id="apply_staff_entry")
    async def staff_apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("الاستبيان", STAFF_APPLY_TERMS, APPLY_IMAGE_URL)
        await interaction.response.send_message(embed=embed, view=StaffTermsView(), ephemeral=True)

    @discord.ui.button(label="Kick Apply", style=discord.ButtonStyle.success, custom_id="apply_kick_entry")
    async def kick_apply(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("الاستبيان", KICK_APPLY_TERMS, APPLY_IMAGE_URL)
        await interaction.response.send_message(embed=embed, view=KickTermsView(), ephemeral=True)

class StaffTermsView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="I have read and agree to the terms", style=discord.ButtonStyle.success, custom_id="staff_terms_agree")
    async def agree(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(StaffApplyModalPart1())

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, custom_id="staff_terms_back")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("التقديم", "# التقديم", APPLY_IMAGE_URL)
        await interaction.response.edit_message(embed=embed, view=ApplyEntryView())

class KickTermsView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="I have read and agree to the terms", style=discord.ButtonStyle.success, custom_id="kick_terms_agree")
    async def agree(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(KickApplyModal())

    @discord.ui.button(label="Back", style=discord.ButtonStyle.secondary, custom_id="kick_terms_back")
    async def back(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("التقديم", "# التقديم", APPLY_IMAGE_URL)
        await interaction.response.edit_message(embed=embed, view=ApplyEntryView())

class ApplicationReviewView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    def disable_all(self):
        for item in self.children:
            item.disabled = True

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if not has_any_role(interaction.user, MANAGEMENT_ROLE_IDS):
            await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
            return False
        return True

    @discord.ui.button(label="قبول", style=discord.ButtonStyle.success, custom_id="app_accept")
    async def accept(self, interaction: discord.Interaction, button: discord.ui.Button):
        await handle_application_review(interaction, interaction.message.id, "accept", None)

    @discord.ui.button(label="رفض", style=discord.ButtonStyle.danger, custom_id="app_reject")
    async def reject(self, interaction: discord.Interaction, button: discord.ui.Button):
        await handle_application_review(interaction, interaction.message.id, "reject", None)

    @discord.ui.button(label="قبول بسبب", style=discord.ButtonStyle.primary, custom_id="app_accept_reason")
    async def accept_reason(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(ReasonModal("سبب القبول", "accept_reason", interaction.message.id))

    @discord.ui.button(label="رفض بسبب", style=discord.ButtonStyle.secondary, custom_id="app_reject_reason")
    async def reject_reason(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(ReasonModal("سبب الرفض", "reject_reason", interaction.message.id))

class TicketTypeSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Support Ticket", value="support"),
            discord.SelectOption(label="Girl Ticket", value="girl"),
            discord.SelectOption(label="Administrator Ticket", value="administrator")
        ]
        super().__init__(placeholder="اختر نوع التذكرة", options=options, custom_id="ticket_type_select")

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_modal(TicketReasonModal(self.values[0]))

class TicketTypeSelectView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(TicketTypeSelect())

class TicketPanelView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Open Ticket", style=discord.ButtonStyle.success, custom_id="ticket_panel_open")
    async def open_ticket(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("فتح تذكرة", "اختر نوع التذكرة من القائمة.")
        await interaction.response.send_message(embed=embed, view=TicketTypeSelectView(), ephemeral=True)

    @discord.ui.button(label="Some Information", style=discord.ButtonStyle.secondary, custom_id="ticket_panel_info")
    async def ticket_info(self, interaction: discord.Interaction, button: discord.ui.Button):
        embed = build_embed("Some Information", "اختر النوع المناسب لتذكرتك، ثم اكتب السبب بشكل واضح.")
        await interaction.response.send_message(embed=embed, ephemeral=True)

class TicketActionView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Claim", style=discord.ButtonStyle.primary, custom_id="ticket_claim")
    async def claim(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not has_any_role(interaction.user, SUPPORT_ROLE_SET):
            return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)

        tickets = load_json("tickets.json", {})
        data = tickets.get(str(interaction.channel.id))
        if not data:
            return await interaction.response.send_message("هذه التذكرة غير مسجلة.", ephemeral=True)

        data["claimed_by"] = interaction.user.id
        tickets[str(interaction.channel.id)] = data
        save_json("tickets.json", tickets)
        await interaction.response.send_message(f"تم استلام التذكرة بواسطة {interaction.user.mention}")

    @discord.ui.button(label="Close", style=discord.ButtonStyle.danger, custom_id="ticket_close")
    async def close(self, interaction: discord.Interaction, button: discord.ui.Button):
        tickets = load_json("tickets.json", {})
        data = tickets.get(str(interaction.channel.id))
        if not data:
            return await interaction.response.send_message("هذه التذكرة غير مسجلة.", ephemeral=True)

        opener = interaction.guild.get_member(data["opener_id"])
        if opener is None:
            try:
                opener = await bot.fetch_user(data["opener_id"])
            except Exception:
                opener = None

        summary_embed = build_embed(
            "Ticket Summary",
            f"**النوع:** {data.get('type')}\n**السبب:** {data.get('reason')}\n**المغلق بواسطة:** {interaction.user.mention}"
        )
        if opener:
            await safe_dm(opener, embed=summary_embed, view=RatingView())

        log_channel = interaction.guild.get_channel(TICKET_CLOSE_LOG_CHANNEL_ID)
        if log_channel:
            log_embed = build_embed(
                "Ticket Close Log",
                f"**المستخدم:** <@{data['opener_id']}>\n**النوع:** {data.get('type')}\n**السبب:** {data.get('reason')}\n**المغلق بواسطة:** {interaction.user.mention}\n**الروم:** {interaction.channel.name}"
            )
            await log_channel.send(embed=log_embed)

        data["status"] = "closed"
        data["closed_by"] = interaction.user.id
        data["closed_at"] = int(time.time())
        tickets[str(interaction.channel.id)] = data
        save_json("tickets.json", tickets)

        await interaction.response.send_message("سيتم حذف التذكرة بعد 5 ثوانٍ.")
        await asyncio.sleep(5)
        try:
            await interaction.channel.delete(reason="Ticket closed")
        except Exception:
            pass

class RatingView(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)
        for i in range(1, 6):
            self.add_item(RatingButton(i))

class RatingButton(discord.ui.Button):
    def __init__(self, rating: int):
        super().__init__(label=f"{rating} ⭐", style=discord.ButtonStyle.secondary, custom_id=f"ticket_rate_{rating}")
        self.rating = rating

    async def callback(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"شكرًا على تقييمك: {self.rating}/5", ephemeral=True)
        for item in self.view.children:
            item.disabled = True
        try:
            await interaction.message.edit(view=self.view)
        except Exception:
            pass

class SuggestionButtons(BaseSafeView):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="admin accept", style=discord.ButtonStyle.success, custom_id="suggest_admin_accept")
    async def admin_accept(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not has_any_role(interaction.user, MANAGEMENT_ROLE_IDS):
            return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)

        suggestions = load_json("suggestions.json", {})
        data = suggestions.get(str(interaction.message.id))
        if not data:
            return await interaction.response.send_message("الاقتراح غير موجود.", ephemeral=True)

        data["status"] = "accepted"
        data["reviewed_by"] = interaction.user.id
        suggestions[str(interaction.message.id)] = data
        save_json("suggestions.json", suggestions)

        embed = interaction.message.embeds[0].copy()
        embed.color = discord.Color.green()
        embed.add_field(name="الحالة", value="تم قبول الاقتراح", inline=False)
        await interaction.response.edit_message(embed=embed, view=self)

    @discord.ui.button(label="admin reject", style=discord.ButtonStyle.danger, custom_id="suggest_admin_reject")
    async def admin_reject(self, interaction: discord.Interaction, button: discord.ui.Button):
        if not has_any_role(interaction.user, MANAGEMENT_ROLE_IDS):
            return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)

        suggestions = load_json("suggestions.json", {})
        data = suggestions.get(str(interaction.message.id))
        if not data:
            return await interaction.response.send_message("الاقتراح غير موجود.", ephemeral=True)

        data["status"] = "rejected"
        data["reviewed_by"] = interaction.user.id
        suggestions[str(interaction.message.id)] = data
        save_json("suggestions.json", suggestions)

        embed = interaction.message.embeds[0].copy()
        embed.color = discord.Color.red()
        embed.add_field(name="الحالة", value="تم رفض الاقتراح", inline=False)
        await interaction.response.edit_message(embed=embed, view=self)

    @discord.ui.button(label="👍", style=discord.ButtonStyle.primary, custom_id="suggest_upvote")
    async def upvote(self, interaction: discord.Interaction, button: discord.ui.Button):
        await vote_suggestion(interaction, "up")

    @discord.ui.button(label="👎", style=discord.ButtonStyle.secondary, custom_id="suggest_downvote")
    async def downvote(self, interaction: discord.Interaction, button: discord.ui.Button):
        await vote_suggestion(interaction, "down")

# =========================================================
# LOGIC
# =========================================================
async def handle_application_review(interaction: discord.Interaction, message_id: int, action_type: str, reason: str | None):
    apps = load_json("applications.json", {})
    app_data = apps.get(str(message_id))
    if not app_data:
        if interaction.response.is_done():
            return await interaction.followup.send("لم يتم العثور على الطلب.", ephemeral=True)
        return await interaction.response.send_message("لم يتم العثور على الطلب.", ephemeral=True)

    user = interaction.guild.get_member(app_data["user_id"])
    if user is None:
        try:
            user = await bot.fetch_user(app_data["user_id"])
        except Exception:
            user = None

    accepted = action_type in ("accept", "accept_reason")

    embed = interaction.message.embeds[0] if interaction.message.embeds else discord.Embed(title="Application")
    embed = embed.copy()
    embed.color = discord.Color.green() if accepted else discord.Color.red()
    embed.set_image(url=SUCCESS_IMAGE_URL if accepted else FAIL_IMAGE_URL)
    embed.add_field(name="الحالة النهائية", value="مقبول" if accepted else "مرفوض", inline=False)
    if reason:
        embed.add_field(name="السبب", value=reason, inline=False)
    embed.set_footer(text=f"Reviewed by {interaction.user} | {interaction.user.id}")

    if accepted and isinstance(user, discord.Member):
        role = interaction.guild.get_role(APPLICATION_ACCEPT_ROLE_ID)
        if role:
            try:
                await user.add_roles(role, reason="Application accepted")
            except Exception:
                pass

    if user:
        if accepted and reason:
            await safe_dm(user, content=f"🎉 ألف مبروك!\n\nتم قبولك في الإدارة 👑\nالسبب: {reason}\n\nنتمنى لك التوفيق والنجاح معنا 🔥")
        elif accepted:
            await safe_dm(user, content="🎉 ألف مبروك!\n\nتم قبولك في الإدارة بنجاح 👑\nنبارك لك انضمامك لفريق العمل ونتمنى لك التوفيق والتميز معنا 🔥\n\nحافظ على نشاطك والتزامك وكن قد المسؤولية 💪")
        elif reason:
            await safe_dm(user, content=f"تم رفض تقديمك.\nالسبب: {reason}")
        else:
            await safe_dm(user, content="تم رفض تقديمك.")

    apps[str(message_id)]["status"] = "accepted" if accepted else "rejected"
    apps[str(message_id)]["reason"] = reason
    apps[str(message_id)]["reviewed_by"] = interaction.user.id
    save_json("applications.json", apps)

    disabled = ApplicationReviewView()
    disabled.disable_all()

    if interaction.response.is_done():
        await interaction.message.edit(embed=embed, view=disabled)
        await interaction.followup.send("تمت المراجعة.", ephemeral=True)
    else:
        await interaction.response.edit_message(embed=embed, view=disabled)

async def vote_suggestion(interaction: discord.Interaction, vote_type: str):
    suggestions = load_json("suggestions.json", {})
    data = suggestions.get(str(interaction.message.id))
    if not data:
        return await interaction.response.send_message("الاقتراح غير موجود.", ephemeral=True)

    voters = data.setdefault("voters", {})
    uid = str(interaction.user.id)
    if uid in voters:
        return await interaction.response.send_message("صوتت بالفعل.", ephemeral=True)

    voters[uid] = vote_type
    if vote_type == "up":
        data["upvotes"] = data.get("upvotes", 0) + 1
    else:
        data["downvotes"] = data.get("downvotes", 0) + 1

    suggestions[str(interaction.message.id)] = data
    save_json("suggestions.json", suggestions)

    embed = interaction.message.embeds[0].copy()
    embed.set_footer(text=f"👍 {data.get('upvotes', 0)} | 👎 {data.get('downvotes', 0)}")
    await interaction.response.edit_message(embed=embed, view=SuggestionButtons())

# =========================================================
# EVENTS
# =========================================================
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} ({bot.user.id})")
    await create_or_send_panels()

@bot.event
async def on_member_join(member: discord.Member):
    channel = member.guild.get_channel(WELCOME_CHANNEL_ID)
    if not channel:
        return

    embed = discord.Embed(
        title="أهلًا وسهلًا بك",
        description=(
            f"مرحبًا {member.mention} في **Turki Community** 👋\n\n"
            f"💬 الشات: <#{CHAT_CHANNEL_ID}>\n"
            f"📜 القوانين: <#{RULES_CHANNEL_ID}>\n"
            f"🛠️ الدعم: <#{SUPPORT_CHANNEL_ID}>"
        ),
        color=discord.Color.green()
    )
    embed.set_thumbnail(url=member.display_avatar.url)
    await channel.send(embed=embed)

@bot.event
async def on_message(message: discord.Message):
    if message.author.bot or not message.guild:
        return

    # Auto reactions + auto thread
    if message.channel.id in AUTO_THREAD_CHANNEL_IDS:
        for emoji_id in AUTO_REACTION_EMOJIS:
            emoji = bot.get_emoji(emoji_id)
            if emoji:
                try:
                    await message.add_reaction(emoji)
                except Exception:
                    pass
        try:
            if not message.thread and hasattr(message, "create_thread"):
                await message.create_thread(name=f"Thread - {message.author.display_name}"[:100])
        except Exception:
            pass

    # Suggestion system
    if message.channel.id == SUGGESTIONS_CHANNEL_ID:
        try:
            content = message.content.strip()
            await message.delete()
            if content:
                embed = discord.Embed(
                    title="اقتراح جديد",
                    description=f"**المرسل:** {message.author.mention}\n\n{content}",
                    color=discord.Color.blurple()
                )
                embed.set_footer(text="👍 0 | 👎 0")
                sent = await message.channel.send(embed=embed, view=SuggestionButtons())
                data = load_json("suggestions.json", {})
                data[str(sent.id)] = {
                    "author_id": message.author.id,
                    "content": content,
                    "status": "pending",
                    "upvotes": 0,
                    "downvotes": 0,
                    "voters": {},
                    "created_at": int(time.time())
                }
                save_json("suggestions.json", data)
        except Exception:
            pass
        return

    await handle_level_message(message)
    await handle_message_counts(message)

    await bot.process_commands(message)

async def handle_message_counts(message: discord.Message):
    counts = load_json("message_counts.json", {})
    uid = str(message.author.id)
    counts[uid] = counts.get(uid, 0) + 1
    save_json("message_counts.json", counts)

async def handle_level_message(message: discord.Message):
    user_id = str(message.author.id)
    now = time.time()

    cooldowns = load_json("message_cooldowns.json", {})
    last_time = cooldowns.get(user_id, 0)
    if now - last_time < 10:
        return

    cooldowns[user_id] = now
    save_json("message_cooldowns.json", cooldowns)

    levels = load_json("levels.json", {})
    info = levels.get(user_id, {"xp": 0, "level": 0})
    old_level = info["level"]

    info["xp"] += 10
    new_level = get_level_from_xp(info["xp"])
    info["level"] = new_level
    levels[user_id] = info
    save_json("levels.json", levels)

    if new_level > old_level:
        new_role = await assign_level_role(message.author, new_level)
        announce_channel = message.guild.get_channel(LEVEL_ANNOUNCE_CHANNEL_ID)
        if announce_channel:
            text = f"🥳 Congratulations, {message.author.mention}!\nYou climbed from level {old_level} to {new_level}. Keep it up!"
            if new_role:
                text += f"\n🎖️ New Role: {new_role.mention}"
            await announce_channel.send(text)

# =========================================================
# MODERATION COMMANDS
# =========================================================
def staff_check(interaction: discord.Interaction) -> bool:
    return has_any_role(interaction.user, MANAGEMENT_ROLE_IDS)

def say_check(interaction: discord.Interaction) -> bool:
    return has_any_role(interaction.user, SAY_ALLOWED_ROLE_IDS)

@bot.tree.command(name="kick", description="Kick a member", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(member="العضو", reason="السبب")
async def kick_cmd(interaction: discord.Interaction, member: discord.Member, reason: str = "No reason"):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    try:
        await member.kick(reason=reason)
        await interaction.response.send_message(f"تم طرد {member.mention}\nالسبب: {reason}")
    except Exception as e:
        await interaction.response.send_message(f"فشل الطرد: {e}", ephemeral=True)

@bot.tree.command(name="ban", description="Ban a member", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(member="العضو", reason="السبب")
async def ban_cmd(interaction: discord.Interaction, member: discord.Member, reason: str = "No reason"):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    try:
        await member.ban(reason=reason)
        await interaction.response.send_message(f"تم حظر {member.mention}\nالسبب: {reason}")
    except Exception as e:
        await interaction.response.send_message(f"فشل الحظر: {e}", ephemeral=True)

@bot.tree.command(name="timeout", description="Timeout a member", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(member="العضو", minutes="بالدقائق", reason="السبب")
async def timeout_cmd(interaction: discord.Interaction, member: discord.Member, minutes: app_commands.Range[int, 1, 40320], reason: str = "No reason"):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    try:
        await member.timeout(timedelta(minutes=minutes), reason=reason)
        await interaction.response.send_message(f"تم إعطاء {member.mention} تايم أوت لمدة {minutes} دقيقة.\nالسبب: {reason}")
    except Exception as e:
        await interaction.response.send_message(f"فشل الأمر: {e}", ephemeral=True)

@bot.tree.command(name="untimeout", description="Remove timeout", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(member="العضو")
async def untimeout_cmd(interaction: discord.Interaction, member: discord.Member):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    try:
        await member.timeout(None, reason=f"Untimeout by {interaction.user}")
        await interaction.response.send_message(f"تم فك التايم أوت عن {member.mention}")
    except Exception as e:
        await interaction.response.send_message(f"فشل الأمر: {e}", ephemeral=True)

@bot.tree.command(name="clear", description="Clear messages", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(amount="عدد الرسائل")
async def clear_cmd(interaction: discord.Interaction, amount: app_commands.Range[int, 1, 100]):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    await interaction.response.defer(ephemeral=True)
    deleted = await interaction.channel.purge(limit=amount)
    await interaction.followup.send(f"تم حذف {len(deleted)} رسالة.", ephemeral=True)

@bot.tree.command(name="lock", description="Lock current channel", guild=discord.Object(id=GUILD_ID))
async def lock_cmd(interaction: discord.Interaction):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
    overwrite.send_messages = False
    await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
    await interaction.response.send_message("تم قفل الروم.")

@bot.tree.command(name="unlock", description="Unlock current channel", guild=discord.Object(id=GUILD_ID))
async def unlock_cmd(interaction: discord.Interaction):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
    overwrite.send_messages = True
    await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
    await interaction.response.send_message("تم فتح الروم.")

@bot.tree.command(name="warn", description="Warn a member", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(member="العضو", reason="السبب")
async def warn_cmd(interaction: discord.Interaction, member: discord.Member, reason: str):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    warnings = load_json("warnings.json", {})
    uid = str(member.id)
    warnings.setdefault(uid, [])
    warnings[uid].append({"reason": reason, "by": interaction.user.id, "time": int(time.time())})
    save_json("warnings.json", warnings)
    await interaction.response.send_message(f"تم تحذير {member.mention}\nالسبب: {reason}")

@bot.tree.command(name="unwarn", description="Remove last warn", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(member="العضو")
async def unwarn_cmd(interaction: discord.Interaction, member: discord.Member):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    warnings = load_json("warnings.json", {})
    uid = str(member.id)
    if uid not in warnings or not warnings[uid]:
        return await interaction.response.send_message("ما عنده تحذيرات.", ephemeral=True)
    removed = warnings[uid].pop()
    save_json("warnings.json", warnings)
    await interaction.response.send_message(f"تمت إزالة آخر تحذير عن {member.mention}\nالسبب السابق: {removed['reason']}")

@bot.tree.command(name="say", description="Send message to a channel", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(channel="الروم", text="النص")
async def say_cmd(interaction: discord.Interaction, channel: discord.TextChannel, text: str):
    if not say_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    try:
        await channel.send(text)
        await interaction.response.send_message("تم الإرسال.", ephemeral=True)
    except Exception as e:
        await interaction.response.send_message(f"فشل الإرسال: {e}", ephemeral=True)

@bot.tree.command(name="saytemp", description="Send temporary message", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(channel="الروم", text="النص", seconds="المدة بالثواني")
async def saytemp_cmd(interaction: discord.Interaction, channel: discord.TextChannel, text: str, seconds: app_commands.Range[int, 1, 86400]):
    if not say_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    try:
        sent = await channel.send(text)
        await interaction.response.send_message(f"تم الإرسال وسيتم الحذف بعد {seconds} ثانية.", ephemeral=True)
        await asyncio.sleep(seconds)
        try:
            await sent.delete()
        except Exception:
            pass
    except Exception as e:
        if interaction.response.is_done():
            await interaction.followup.send(f"فشل الإرسال أو الحذف: {e}", ephemeral=True)
        else:
            await interaction.response.send_message(f"فشل الإرسال أو الحذف: {e}", ephemeral=True)

# =========================================================
# JAIL SYSTEM
# =========================================================
@bot.tree.command(name="jail", description="Jail a user", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(user="العضو", reason="السبب")
async def jail_cmd(interaction: discord.Interaction, user: discord.Member, reason: str):
    if not has_any_role(interaction.user, MANAGEMENT_ROLE_IDS):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)

    jail_role = interaction.guild.get_role(JAIL_ROLE_ID)
    if not jail_role:
        return await interaction.response.send_message("رتبة السجن غير موجودة.", ephemeral=True)

    saved = load_json("jail_roles.json", {})
    member_roles = [r.id for r in user.roles if r != interaction.guild.default_role and r.id != JAIL_ROLE_ID]
    saved[str(user.id)] = member_roles
    save_json("jail_roles.json", saved)

    try:
        if member_roles:
            roles_to_remove = [interaction.guild.get_role(rid) for rid in member_roles if interaction.guild.get_role(rid)]
            if roles_to_remove:
                await user.remove_roles(*roles_to_remove, reason=f"Jailed by {interaction.user}")
        await user.add_roles(jail_role, reason=f"Jailed by {interaction.user}")
    except Exception as e:
        return await interaction.response.send_message(f"فشل سجن العضو: {e}", ephemeral=True)

    jail_channel = interaction.guild.get_channel(JAIL_CHANNEL_ID)
    if jail_channel:
        await jail_channel.send(
            f"⚖️ إعلان رسمي من إدارة السجن المركزي لسيرفر تركي ⚖️\n\n"
            f"تم القبض على المواطن {user.mention} بعد تحقيقات طويلة ومطاردات شرسة استمرت ٣ دقايق ونص 😤\n"
            f"الجرائم المنسوبة إليه تتضمن: {reason} 😂\n\n"
            f"وعليه، تم تحويله إلى السجن الانفرادي حيث لا يوجد سوى روم واحد وصوت الصدى فقط...\n"
            f"نرجو من الأصدقاء إرسال وجبات افتراضية ودعوات بالحرية .\n\n"
            f"🔒 مدة الحكم: غير معروفة (يعتمد على مزاج الإدارة)\n"
            f"🧃 حقوق السجين: ولا شي غير التفكير بأفعاله.\n"
            f"https://tenor.com/view/dj-khaled-jailed-dj-khaled-dj-khaled-dancing-jail-jailed-gif-5775727153817439120"
        )

    await interaction.response.send_message(f"تم سجن {user.mention}")

@bot.tree.command(name="unjail", description="Unjail a user", guild=discord.Object(id=GUILD_ID))
@app_commands.describe(user="العضو")
async def unjail_cmd(interaction: discord.Interaction, user: discord.Member):
    if not has_any_role(interaction.user, MANAGEMENT_ROLE_IDS):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)

    jail_role = interaction.guild.get_role(JAIL_ROLE_ID)
    saved = load_json("jail_roles.json", {})
    old_role_ids = saved.get(str(user.id), [])

    try:
        if jail_role in user.roles:
            await user.remove_roles(jail_role, reason=f"Unjailed by {interaction.user}")

        roles_to_restore = [interaction.guild.get_role(rid) for rid in old_role_ids if interaction.guild.get_role(rid)]
        if roles_to_restore:
            await user.add_roles(*roles_to_restore, reason=f"Roles restored after unjail by {interaction.user}")

        if str(user.id) in saved:
            del saved[str(user.id)]
            save_json("jail_roles.json", saved)
    except Exception as e:
        return await interaction.response.send_message(f"فشل فك السجن: {e}", ephemeral=True)

    jail_channel = interaction.guild.get_channel(JAIL_CHANNEL_ID)
    if jail_channel:
        await jail_channel.send(
            f"🔓 تم فك سجن {user.mention} بنجاح! (تم تحديث السجل وإزالة الرتبة).\n"
            f"🔓 تم الإفراج عن {user.mention} رسميًا!\n"
            f"عاد إلى المجتمع بعد فترة تأمل قصيرة في الزنزانة،\n"
            f"نرجو منه يتعلم من تجربته... أو على الأقل ما يرجع بسرعة 😂\n"
            f"https://tenor.com/view/jail-release-natev-gif-22733511"
        )

    await interaction.response.send_message(f"تم فك سجن {user.mention}")

# =========================================================
# BEST MEMBER SYSTEM
# =========================================================
async def top_member_by_filter(guild: discord.Guild, role_filter=None):
    counts = load_json("message_counts.json", {})
    best_member = None
    best_count = -1

    for uid, count in counts.items():
        member = guild.get_member(int(uid))
        if not member or member.bot:
            continue

        if role_filter == "support":
            allowed = is_support_member(member)
        elif role_filter == "normal":
            allowed = is_normal_member(member)
        else:
            allowed = True

        if allowed and count > best_count:
            best_member = member
            best_count = count

    return best_member, best_count

@bot.tree.command(name="best", description="Best normal member", guild=discord.Object(id=GUILD_ID))
async def best_cmd(interaction: discord.Interaction):
    member, count = await top_member_by_filter(interaction.guild, role_filter="normal")
    if not member:
        return await interaction.response.send_message("لا يوجد بيانات.")
    await interaction.response.send_message(f"أفضل عضو عادي: {member.mention}\nعدد الرسائل: {count}")

@bot.tree.command(name="bestsupport", description="Best support member", guild=discord.Object(id=GUILD_ID))
async def bestsupport_cmd(interaction: discord.Interaction):
    member, count = await top_member_by_filter(interaction.guild, role_filter="support")
    if not member:
        return await interaction.response.send_message("لا يوجد بيانات.")
    await interaction.response.send_message(f"أفضل دعم: {member.mention}\nعدد الرسائل: {count}")

@bot.tree.command(name="bestsformat", description="Reset best member stats", guild=discord.Object(id=GUILD_ID))
async def bestsformat_cmd(interaction: discord.Interaction):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    save_json("message_counts.json", {})
    await interaction.response.send_message("تم تصفير إحصائيات الرسائل.")

@bot.tree.command(name="formatbestsupport", description="Reset support stats", guild=discord.Object(id=GUILD_ID))
async def formatbestsupport_cmd(interaction: discord.Interaction):
    if not staff_check(interaction):
        return await interaction.response.send_message("ما عندك صلاحية.", ephemeral=True)
    save_json("message_counts.json", {})
    await interaction.response.send_message("تم تصفير إحصائيات الرسائل للدعم.")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN environment variable is missing")

bot.run(TOKEN)