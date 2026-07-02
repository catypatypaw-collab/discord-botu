import discord
from discord.ext import commands
import random
import asyncio

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"🤖 Selam reis, ben geldim! Sunucu bana emanet.")

# --- ULTRA ÇILGIN YENİ KOMUTLAR ---

@bot.command(name="rusruleti")
async def rusruleti(ctx):
    hazne = [False, False, False, False, False, True]
    tetik = random.choice(hazne)
    
    await ctx.send("🔫 Şarjör çevrildi... Kafaya dayandı... Tetik çekiliyor... ⏱️")
    await asyncio.sleep(2)
    
    if tetik:
        await ctx.send(f"💥 **BUMM!** {ctx.author.mention} şansına küs, mermi denk geldi!")
        try:
            await ctx.author.kick(reason="Rus ruletinde kaybetti.")
            await ctx.send(f"💨 {ctx.author.mention} siber alemden uçuruldu!")
        except:
            await ctx.send("🛡️ Yetkim yetmediği için seni uçuramadım ama teknik olarak öldün reis!")
    else:
        await ctx.send(f"⚠️ *TIK!* Boş çıktı... {ctx.author.mention} bugün şanslı günündesin, hayattasın!")

@bot.command(name="tas", aliases=["kağıt", "makas"])
async def tkm(ctx, secim: str = None):
    if not secim:
        await ctx.send("🎮 Oyunu oynamak için seçim yapmalısın! Örnek: `!tas kagit`, `!tas tas` veya `!tas makas`")
        return
        
    secim = secim.lower()
    bot_secimleri = ["tas", "kagit", "makas"]
    bot_secim = random.choice(bot_secimleri)
    
    if secim not in bot_secimleri:
        await ctx.send("❌ Sadece `tas`, `kagit` veya `makas` yazabilirsin!")
        return
        
    mesaj = f"👊 Senin seçimin: **{secim}** | 🤖 Benim seçimim: **{bot_secim}**\n"
    
    if secim == bot_secim:
        mesaj += "🤝 Berabere! Bi' tur daha?"
    elif (secim == "tas" and bot_secim == "makas") or \
         (secim == "kagit" and bot_secim == "tas") or \
         (secim == "makas" and bot_secim == "kagit"):
        mesaj += "🎉 Tebrikler, beni alt ettin!"
    else:
        mesaj += "😜 Ben kazandım! Bot zekası işte ne bekliyordun?"
    await ctx.send(mesaj)

@bot.command()
async def duello(ctx, uye: discord.Member):
    if uye == ctx.author:
        await ctx.send("🧠 Kendi kendinle mi düello atacaksın? Git birini etiketle!")
        return
        
    await ctx.send(f"⚔️ {ctx.author.mention} ve {uye.mention} meydana çıktı! Silahlar çekildi... ⏳")
    await asyncio.sleep(2)
    
    kazanan = random.choice([ctx.author, uye])
    kaybeden = uye if kazanan == ctx.author else ctx.author
    
    await ctx.send(f"🎯 **Hızlı olan kazandı!** {kazanan.mention}, {kaybeden.mention} isimli oyuncuyu tek kurşunla yere serdi!")

@bot.command()
async def firlat(ctx, uye: discord.Member, *, nesne: str):
    isabet = random.randint(0, 100)
    if isabet > 30:
        await ctx.send(f"🎯 {ctx.author.mention} kişisi, {uye.mention} hedefine tam kafadan **{nesne}** fırlattı! Canı çok acımış olmalı. 😂")
    else:
        await ctx.send(f"💨 {ctx.author.mention} kişisi, {uye.mention} hedefine **{nesne}** fırlattı ama ıskaladı! Arkadaşın matrix gibi sıyrıldı.")


# --- DİĞER EĞLENCE KOMUTLARI ---

@bot.command(name="sihirlitop") # İsmi buradan düzelttik reis!
async def sihirlitop(ctx, *, soru):
    cevaplar = [
        "Kesinlikle evet! 🌟",
        "Buna hiç şüphen olmasın. 😎",
        "Aklından bile geçirme, imkansız. 🛑",
        "Şu an kestiremiyorum, sonra tekrar sor. 🌀",
        "Zor ama imkansız değil hani... 😉"
    ]
    await ctx.send(f"🔮 **Soru:** {soru}\n✨ **Sihirli Kürenin Cevabı:** {random.choice(cevaplar)}")

@bot.command()
async def sirrim(ctx, *, itiraf):
    await ctx.message.delete()
    await ctx.send(f"🕵️‍♂️ **Aramızdan birinin gizli sırrı:**\n\"{itiraf}\" \n*(Kimin yazdığını asla söylemem!)*")

@bot.command()
async def ilteri(ctx, uye: discord.Member):
    iltifatlar = [
        f"{uye.mention}, gözlerin o kadar güzel ki sunucudaki tüm lagı, donmayı unutturuyor. 😍",
        f"{uye.mention}, seninle sesli kanalda oturmak, arkada çalan en güzel şarkı gibi.",
        f"{uye.mention}, buranın neşesi kesinlikle sensin, sen yoksun burası bomboş. ✨",
        f"{uye.mention}, klavyene basan parmakların dert görmesin, harika bir detaysın."
    ]
    await ctx.send(f"❤️ {ctx.author.mention} uyardı ve {uye.mention} için bir iltifat bıraktı:\n*{random.choice(iltifatlar)}*")

@bot.command()
async def gununozlusozi(ctx):
    sozler = [
        "Dün bitti, yarın henüz gelmedi. Bugünün tadını çıkar, komut yazmaya devam et! 🌟",
        "Hayat kısa, kuralları esnet, hızlı affet, gerçekten sev ve seni güldüren hiçbir şeye pişman olma.",
        "Başarı, her düştüğünde ayağa kalkıp 'Nerede kalmıştık?' diyebilmektir. 💪",
        "Unutma, en karanlık gece bile sona erer ve güneş tekrar doğar. 🌅"
    ]
    await ctx.send(f"📖 **Günün Özlü Sözü:**\n*{random.choice(sozler)}*")

@bot.command()
async def kaderim(ctx, uye: discord.Member):
    uyum = random.randint(0, 100)
    if uyum > 80:
        yorum = "Siz ruh ikizisiniz, nikah dairesi randevusunu alın derim! 💍"
    elif uyum > 40:
        yorum = "Ortam biraz ılık, iyi bir arkadaşlık olur bundan. 👍"
    else:
        yorum = "Aman aman, yan yana bile gelmeyin, elektrikler hiç uyuşmuyor! ❌"
    await ctx.send(f"💘 {ctx.author.mention} ve {uye.mention} arasındaki kader bağı ölçüldü: **%{uyum}**\n*{yorum}*")

@bot.command()
async def havadurumu(ctx):
    durumlar = [
        "Bugün hava tam yatıp uyumalık, dışarısı yalan dolan. 🌧️",
        "Gökten çiğ köfte yağma riski var, yanınıza lavaş alın! 🌯",
        "Hava o kadar sıcak ki beynim eridi, komut falan yazmayın bana. ☀️",
        "Kutup ayıları kapıda geziniyor, kombiyi kökleyin! ❄️"
    ]
    await ctx.send(f"🌈 **Gelecekten Hava Tahmini:** {random.choice(durumlar)}")

@bot.command()
async def kafaayari(ctx, uye: discord.Member):
    durumlar = [
        "Kafası pırıl pırıl, hiç kullanılmamış.",
        "Geri dönüşü olmayan yollara girmiş, Allah kurtarsın.",
        "Biraz kırık var ama idare eder, samimiyeti yeter."
    ]
    await ctx.send(f"🧠 {uye.mention} için kafa ayarı yapılıyor...\n**Durum:** {random.choice(durumlar)}")

@bot.command()
async def zar(ctx):
    bot_zari = random.randint(1, 6)
    senin_zarin = random.randint(1, 6)
    mesaj = f"🎲 Sen attın: **{senin_zarin}** | Ben attım: **{bot_zari}**\n"
    if senin_zarin > bot_zari:
        mesaj += "🎉 Helal, sen kazandın!"
    elif bot_zari > senin_zarin:
        mesaj += "😜 Ben kazandım, şansına küs."
    else:
        mesaj += "🤝 Berabere bitti, bir daha atalım."
    await ctx.send(mesaj)

@bot.command()
async def efkar(ctx):
    seviye = random.randint(0, 100)
    sozler = [
        "Bugün de masadayız yani...",
        "Gönlüne sağlık, hayat yormuş seni.",
        "Aman aman, seninki dert değil be kanka.",
        "Kapat kapat, dükkanı kapattık bu dertle."
    ]
    await ctx.send(f"🚬 Efkar seviyeniz ölçüldü: **%{seviye}**\n*{random.choice(sozler)}*")


# --- YÖNETİM & PROFİL KOMUTLARI ---

@bot.command()
@commands.has_permissions(kick_members=True)
async def ucur(ctx, uye: discord.Member, *, neden="Canımız öyle istedi."):
    await uye.kick(reason=neden)
    await ctx.send(f"💨 {uye.mention} arkasına bile bakmadan sunucudan uçuruldu! Sebep: {neden}")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, uye: discord.Member, *, neden="Sınırı aştı."):
    await uye.ban(reason=neden)
    await ctx.send(f"🔨 {uye.mention} kapının önüne kondu, bir daha da gelemez! Sebep: {neden}")

@bot.command()
async def profil(ctx):
    bot_avatar_url = bot.user.avatar.url if bot.user.avatar else bot.user.default_avatar.url
    arka_plan = "https://images.unsplash.com/photo-1516259762381-22954d7d3ad2"
    embed = discord.Embed(
        title=f"👋 Selam, Ben {bot.user.name}!", 
        description=f"Senin için buradayım, komutları yazman yeterli. 😉", 
        color=discord.Color.blue()
    )
    embed.set_thumbnail(url=bot_avatar_url)
    embed.set_image(url=arka_plan)
    embed.set_footer(text="Her zaman hizmetinizde.")
    await ctx.send(embed=embed)

@bot.command()
async def lafsok(ctx, uye: discord.Member):
    laflar = [
        f"{uye.mention}, laf sokardım ama hiç enerjim yok, git başımdan.",
        f"{uye.mention}, seninle laf dalaşına girerdim de değmezsin be kanka.",
        f"{uye.mention}, her şeye bir cevabın var ama içi bomboş be ya."
    ]
    await ctx.send(random.choice(laflar))

@bot.command()
async def kumar(ctx):
    emoji_listesi = ["🪙", "💎", "🔥", "💩"]
    s1 = random.choice(emoji_listesi)
    s2 = random.choice(emoji_listesi)
    s3 = random.choice(emoji_listesi)
    sonuc = f"🎰 Şansını denedin: {s1} {s2} {s3}\n"
    if s1 == s2 == s3:
        sonuc += f"🎉 {ctx.author.mention} Ooo büyük vurdun helal olsun!"
    else:
        sonuc += f"💸 {ctx.author.mention} Gitti paracıklar, bir dahakine artık."
    await ctx.send(sonuc)

@bot.command()
async def yazitura(ctx):
    sonuc = random.choice(["YAZI", "TURA"])
    await ctx.send(f"🪙 Parayı attım, gelen sonuç: **{sonuc}**!")

bot.run("MTUyMjE5MjM0MDQ1NzA5NTM2MA.G1PaV-.l4k2GCpe3BJJKnV1SEF-7OYixUKCfxm7d9dL1k")
