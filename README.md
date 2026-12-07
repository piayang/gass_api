# Gass API

ລະບົບ API ສຳລັບບັນທຶກຂໍ້ມູນປ້ຳນ້ຳມັນປະຈຳວັນ: ການເປີດ/ປິດຮອບ, ການນຳເຂົ້ານ້ຳມັນ, ການລົງນ້ຳມັນໃສ່ຖັງ, ການແທກຖັງ ແລະ ເລກໜ້າປ້ຳທ້າຍກະ.

## Tech Stack

| ສ່ວນ | ເຄື່ອງມື |
|---|---|
| ພາສາ | Python 3.11.9 |
| Web framework | FastAPI + Uvicorn |
| ORM | SQLAlchemy 2.0 |
| Database | MySQL (ແລ່ນໃນ Docker) + PyMySQL |
| Settings | pydantic-settings |
| Terminal | Git Bash (Windows) |

## ໂຄງສ້າງ Project

```
gass_api/
├── venv/
├── requirements.txt
├── .gitignore
├── README.md
└── app/
    ├── main.py              # ເລີ່ມ FastAPI, ສ້າງຕາຕະລາງ, ລວມ router
    ├── core/
    │   ├── .env             # ຄ່າເຊື່ອມຕໍ່ DB (ບໍ່ຂຶ້ນ Git)
    │   ├── config.py        # ອ່ານຄ່າຈາກ .env
    │   └── permissions.py   # Role ແລະ ສິດ
    ├── db/
    │   └── database.py      # engine, session, Base, get_db()
    ├── models/              # ຕາຕະລາງ MySQL (SQLAlchemy)
    ├── schemas/             # ກວດຂໍ້ມູນ request/response (Pydantic)
    ├── routers/             # API endpoints
    └── services/
        └── tank_calc.py     # ແປງຄວາມສູງຖັງ (cm) → ລີດ
```

## ການຕິດຕັ້ງ (Git Bash)

### 1. ສ້າງ venv ແລະ ຕິດຕັ້ງ package

```bash
cd gass_api
python -m venv venv
source venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 2. ສ້າງ database ໃນ MySQL

```bash
winpty docker exec -it <container_name> mysql -u root -p
```

```sql
CREATE DATABASE IF NOT EXISTS gass_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

### 3. ສ້າງໄຟລ໌ `app/core/.env`

ຕ້ອງມີ 5 key ນີ້ (ໃສ່ຄ່າຂອງຕົນເອງ):

| Key | ຄວາມໝາຍ |
|---|---|
| `DB_HOST` | host ຂອງ MySQL (ເຊັ່ນ `127.0.0.1`) |
| `DB_PORT` | port ທີ່ Docker ເປີດອອກມາ (ກວດດ້ວຍ `docker port <container_name>`) |
| `DB_USER` | user ຂອງ MySQL |
| `DB_PASSWORD` | ລະຫັດຜ່ານ MySQL |
| `DB_NAME` | `gass_db` |

> ⚠️ ຫ້າມ commit `.env` ຂຶ້ນ Git. `.gitignore` ກັນໄວ້ແລ້ວ.

### 4. Run

```bash
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ກວດ DB: http://127.0.0.1:8000/health/db

ຕອນ run, ລະບົບຈະສ້າງຕາຕະລາງທີ່ຍັງບໍ່ມີໃຫ້ອັດຕະໂນມັດ (`Base.metadata.create_all`).

## ຕາຕະລາງ (12 ຕາຕະລາງ, ບໍ່ມີ Foreign Key)

ທຸກຕາຕະລາງເປັນເອກະລາດຕໍ່ກັນ. ການກວດວ່າ id ທີ່ອ້າງອີງມີຢູ່ແທ້ບໍ່ ແມ່ນເຮັດໃນ API.

### ຂໍ້ມູນພື້ນຖານ

| ຕາຕະລາງ | ໜ້າທີ່ |
|---|---|
| `tb_user` | ຜູ້ໃຊ້ ແລະ role (`admin` / `manager` / `staff`) |
| `tb_rounds` | ການເປີດ/ປິດຮອບ (ກະ) |
| `tb_exchange_rate` | ອັດຕາແລກປ່ຽນປະຈຳວັນ ຕາມສະກຸນເງິນ |
| `tb_cases` | ຕູ້ຈ່າຍ |
| `tb_gass` | ປະເພດນ້ຳມັນ |
| `tb_gassprice_daily` | ລາຄາຕົ້ນທຶນ ແລະ ລາຄາຂາຍນ້ຳມັນປະຈຳວັນ |
| `tb_tanks` | ຖັງນ້ຳມັນ (ເສັ້ນຜ່າສູນກາງ `size_d`, ຄວາມຍາວ `size_l`) |
| `tb_outdoors` | ຫົວຈ່າຍ (ຜູກກັບຖັງ ແລະ ຕູ້ຈ່າຍ) |

### ການບັນທຶກປະຈຳວັນ

| ຕາຕະລາງ | ໜ້າທີ່ |
|---|---|
| `tb_import_gass` | ນຳເຂົ້ານ້ຳມັນ |
| `tb_stockin_tank` | ລົງນ້ຳມັນໃສ່ຖັງ ແລະ ຄິດໄລ່ຕົ້ນທຶນສະເລ່ຍໃໝ່ |
| `tb_taketank_eod` | ແທກຖັງທ້າຍກະ ເພື່ອທຽບການຂາຍ |
| `tb_outdoor_eod` | ເລກໜ້າປ້ຳທ້າຍກະ |

### ຄ່າສະຖານະ

| Enum | ຄ່າ | ໃຊ້ໃນ |
|---|---|---|
| `UserStatus` | `active`, `resigned` | `tb_user` |
| `UserRole` | `admin`, `manager`, `staff` | `tb_user` |
| `RoundStatus` | `open`, `close` | `tb_rounds.round_status` |
| `RecordStatus` | `active`, `canceled` | `tb_rounds`, `tb_exchange_rate`, `tb_gassprice_daily` |
| `UseStatus` | `use`, `unuse` | `tb_cases`, `tb_gass`, `tb_tanks`, `tb_outdoors` |
| `ApproveStatus` | `open`, `approved`, `canceled` | ຕາຕະລາງບັນທຶກປະຈຳວັນ |

## ສູດຄິດໄລ່

### ແປງຄວາມສູງ → ລີດ (ຖັງທໍ່ກົມນອນ)

```
r = size_d / 2
V (cm³) = size_l × [ r² × acos((r − h) / r) − (r − h) × √(2rh − h²) ]
ລີດ = V / 1000
```

ໃຊ້ຫົວໜ່ວຍ cm ທັງໝົດ. ເບິ່ງ `app/services/tank_calc.py`.

> ສູດນີ້ໃຊ້ກັບຖັງທີ່ປາຍທັງສອງຂ້າງແປ. ຖ້າມີຕາຕະລາງທຽບຂອງຜູ້ຜະລິດ, ຕາຕະລາງທຽບຈະຖືກຕ້ອງກວ່າ.

### ການບັນທຶກປະຈຳວັນ

| ຕາຕະລາງ | ສູດ |
|---|---|
| `tb_stockin_tank` | `stockin_litter = litter_after − litter_before` |
| | `current_unitcost = (litter_before × last_unitcost + stockin_litter × stockin_unitcost) ÷ litter_after` |
| `tb_taketank_eod` | `sold_litter = litter_before + stockin_litter − litter_after` |
| `tb_outdoor_eod` | `sold_litter = num_current − previous_num_before` |

## Role ແລະ ສິດ

| ສິດ | admin | manager | staff |
|---|:-:|:-:|:-:|
| `round.open`: ເປີດຮອບ | ✅ | ✅ | ✅ |
| `round.close`: ປິດຮອບ | ✅ | ✅ | ❌ |
| `record.create`: ບັນທຶກປະຈຳວັນ | ✅ | ✅ | ✅ |
| `record.approve`: ອະນຸມັດ | ✅ | ✅ | ❌ |
| `record.cancel`: ຍົກເລີກ | ✅ | ✅ | ❌ |
| `master.manage`: ຈັດການຂໍ້ມູນພື້ນຖານ | ✅ | ✅ | ❌ |
| `user.manage`: ຈັດການ user | ✅ | ❌ | ❌ |

ແກ້ສິດໄດ້ທີ່ `ROLE_PERMISSIONS` ໃນ `app/core/permissions.py`.

## API Endpoints

### Rounds (`/rounds`)

| Method | Path | ໜ້າທີ່ | ສິດ |
|---|---|---|---|
| `POST` | `/rounds/open` | ເປີດຮອບ | `round.open` |
| `POST` | `/rounds/{round_id}/close` | ປິດຮອບ | `round.close` |
| `GET` | `/rounds/current` | ຮອບທີ່ເປີດຢູ່ປັດຈຸບັນ | - |
| `GET` | `/rounds?ac_date=YYYY-MM-DD` | ລາຍການຮອບ | - |

**ກົດການເປີດຮອບ:**
1. ເປີດຮອບໄດ້ພຽງ 1 ຮອບ ໃນເວລາດຽວ
2. ວັນດຽວກັນ ຮອບດຽວກັນ ເປີດຊ້ຳບໍ່ໄດ້ (ຍົກເວັ້ນຮອບເກົ່າຖືກ `canceled`)
3. ຮອບ 2 ເປີດໄດ້ ເມື່ອຮອບ 1 ຂອງວັນນັ້ນມີແລ້ວ ແລະ ປິດແລ້ວ
4. ຜູ້ເປີດ/ປິດ ຕ້ອງເປັນ user ທີ່ `active` ແລະ ມີສິດ

### ລະຫັດ Error

| Code | ຄວາມໝາຍ |
|---|---|
| `400` | ຂັ້ນຕອນບໍ່ຖືກ |
| `403` | ບໍ່ມີສິດ |
| `404` | ບໍ່ພົບຂໍ້ມູນ |
| `409` | ຂໍ້ມູນຂັດກັບສະຖານະປັດຈຸບັນ |
| `422` | ຂໍ້ມູນທີ່ສົ່ງມາບໍ່ຖືກຮູບແບບ |

## ການປ່ຽນແປງໂຄງສ້າງຕາຕະລາງ

| ກໍລະນີ | ວິທີເຮັດ |
|---|---|
| ເພີ່ມຕາຕະລາງໃໝ່ | ສ້າງ model, import ໃນ `app/models/__init__.py`, ແລ້ວ run uvicorn |
| ເພີ່ມ/ແກ້/ລຶບຄໍລຳ | ແກ້ model ແລ້ວໃຊ້ `ALTER TABLE` ໃນ MySQL (`create_all` ບໍ່ແກ້ຕາຕະລາງທີ່ມີແລ້ວ) |

## ສິ່ງທີ່ຈະເຮັດຕໍ່

- [ ] Login (JWT) ແລະ hash ລະຫັດຜ່ານ. ຕອນນີ້ `userid` ຍັງສົ່ງມານຳ body, ສະນັ້ນຍັງປອມໄດ້
- [ ] API ຈັດການ user
- [ ] API ຂໍ້ມູນພື້ນຖານ (ນ້ຳມັນ, ລາຄາ, ຖັງ, ຕູ້ຈ່າຍ, ຫົວຈ່າຍ, ອັດຕາແລກປ່ຽນ)
- [ ] API ບັນທຶກປະຈຳວັນ 4 ລາຍການ ພ້ອມການອະນຸມັດ/ຍົກເລີກ
- [ ] Function ທີ 5 ຂອງການບັນທຶກປະຈຳວັນ
- [ ] ປ່ຽນຈາກ `create_all` ໄປໃຊ້ Alembic