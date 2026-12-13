<div align="center">

# 🔥 Amjad Hunter 🔥

**Username search across 460+ public sites, from a simple terminal menu**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Platform](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)

by [Amjad Alawad](https://github.com/Amjad-Alawad)

[English](#-features) | [العربية](#-العربية) | [Türkçe](#-türkçe)

</div>

## ✨ Features

- 🔍 Search one username or several at once
- 🧬 Generate name variants (`amjadalawad`, `amjad.alawad`, ...)
- ✅ False-positive filtering: each hit is checked again and compared with a random username
- 🔗 Ready links for Instagram, TikTok, Facebook, X and Snapchat to check by hand
- 📄 HTML, CSV and JSON reports
- ⚡ Concurrent requests with a live progress bar
- 🖱️ Menu driven, no long commands

## 🚀 Quick start

```bash
git clone https://github.com/Amjad-Alawad/Amjad-Hunter.git
cd Amjad-Hunter
```

| System | Run |
|---|---|
| Windows | double-click `start.bat` |
| Linux / macOS | `sh start.sh` |

The first run creates a virtual environment and installs the requirements.

## 🎮 Menu

| Key | Action |
|---|---|
| `1` | Search one username |
| `2` | Search several usernames (space separated) |
| `3` | Try variants of a name |
| `4` | Open the last HTML report |
| `0` | Exit |

## 📊 Reading the results

| Result | Meaning |
|---|---|
| Found | The site reports that the username exists |
| Missing | No sign of the username, or the site does not allow that format |
| Unknown | Blocked, rate limited, failed or unconfirmed. **It does not mean missing** |

Reports are saved in the `reports/` folder.

## 🗂️ Project structure

```text
amjad.py        menu and terminal interface
engine.py       checking logic
sites.py        loads the site rules
report.py       HTML, CSV and JSON reports
data.json       site rules
tests/          tests
```

## 🧪 Test

Run after the first start.

```bash
.venv\Scripts\python tests\test_engine.py     # Windows
.venv/bin/python tests/test_engine.py         # Linux / macOS
```

## ⚠️ Limitations and responsible use

Sites change and block automated requests, so results can be wrong or incomplete. A matching username does not prove it is the same person. Use this tool only for your own accounts or authorized investigations.

## 🙏 Credits

Site rules come from [Sherlock](https://github.com/sherlock-project/sherlock) (MIT). See `SHERLOCK_LICENSE`.

## 🇸🇦 العربية

<div dir="rtl">

أداة تبحث عن اسم المستخدم في أكثر من 460 موقعاً عاماً من خلال قائمة خيارات بسيطة.

**التشغيل:** على ويندوز انقر مرتين على `start.bat`، وعلى لينكس أو ماك نفّذ `sh start.sh`.

**ملاحظة:** النتيجة `Unknown` لا تعني أن الحساب غير موجود، وتطابق الاسم لا يعني أنه الشخص نفسه. استخدم الأداة لحساباتك أو في تحقيق مصرّح به فقط.

</div>

## 🇹🇷 Türkçe

460'tan fazla herkese açık sitede kullanıcı adı arayan, menüyle çalışan bir araç.

**Çalıştırma:** Windows'ta `start.bat` dosyasına çift tıklayın, Linux veya macOS'ta `sh start.sh` komutunu çalıştırın.

**Not:** `Unknown` sonucu hesabın olmadığı anlamına gelmez. Aynı kullanıcı adı aynı kişi olduğunu kanıtlamaz. Yalnızca kendi hesaplarınız veya izinli araştırmalar için kullanın.
