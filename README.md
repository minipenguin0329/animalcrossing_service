# 동물의 숲 보조 서비스

데이터베이스 텀프로젝트 최종 제출용 최소 구현 프로그램입니다.

## 사용 기술

- Python
- Flet
- DuckDB

## 폴더 구조

```text
animal_crossing_service/
├─ main.py
├─ animalcrossing.duckdb
├─ images/
└─ requirements.txt
```

## 실행 방법

1. 필요한 패키지를 설치합니다.

```bash
pip install -r requirements.txt
```

2. 프로그램을 실행합니다.

```bash
flet run main.py
```

또는 다음 명령어로도 실행할 수 있습니다.

```bash
python main.py
```

## 구현 기능

1. 주민 조회
   - `SELECT * FROM Villager`에 해당하는 주민 데이터를 조회합니다.
   - `photo` 컬럼에 저장된 이미지 URL을 화면에 출력합니다.
   - 교수님 실행 환경에서도 이미지가 보이도록 `images/` 폴더의 로컬 이미지를 우선 출력합니다.

2. 아이템 조회
   - `SELECT * FROM Item`에 해당하는 아이템 데이터를 조회합니다.
   - `image` 컬럼에 저장된 이미지 URL을 화면에 출력합니다.
   - 교수님 실행 환경에서도 이미지가 보이도록 `images/` 폴더의 로컬 이미지를 우선 출력합니다.

3. 주민-아이템 JOIN 조회
   - `Villager`, `VillagerItem`, `Item` 3개 테이블을 JOIN합니다.
   - 주민 이름, 종, 아이템 이름, 카테고리를 표 형태로 출력합니다.

## 과제 요구사항 충족 내용

- Flet GUI 구현: `main.py`에서 버튼 기반 GUI 구현
- DuckDB 연동: `duckdb.connect("animalcrossing.duckdb")` 사용
- 3개 테이블 JOIN: `Villager`, `VillagerItem`, `Item` JOIN SQL 실행
- 이미지 출력: DB의 `photo`, `image` 컬럼에 저장된 URL을 증빙으로 보여주고, Flet Image는 프로젝트에 포함된 로컬 이미지 파일을 우선 출력
- GitHub 업로드 가능 구조: `main.py`, `animalcrossing.duckdb`, `requirements.txt`, `images/` 폴더를 함께 올리면 실행 가능

## 캡처하면 좋은 화면

- 주민 조회 버튼 클릭 후 주민 목록과 이미지가 보이는 화면
- 아이템 조회 버튼 클릭 후 아이템 목록과 이미지가 보이는 화면
- 주민-아이템 JOIN 조회 버튼 클릭 후 JOIN 결과표가 보이는 화면
