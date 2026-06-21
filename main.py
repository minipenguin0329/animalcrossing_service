import os
from urllib.parse import urlparse

import duckdb
import flet as ft


# ------------------------------------------------------------
# 동물의 숲 보조 서비스
# ------------------------------------------------------------
# 이 프로그램은 데이터베이스 텀프로젝트 제출용으로 만든 최소 구현 프로그램이다.
# 기능을 많이 넣기보다는 과제에서 요구한 DuckDB 연동, Flet GUI, JOIN 조회,
# 이미지 출력이 실제로 되는지 확인할 수 있게 구성했다.
#
# 사용 기술:
# - Python
# - Flet: 버튼과 조회 결과 화면을 구성
# - DuckDB: animalcrossing.duckdb 파일에 저장된 데이터 조회
# ------------------------------------------------------------


# main.py와 같은 폴더에 있는 DuckDB 파일을 사용한다.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "animalcrossing.duckdb")

# DB에는 이미지 URL이 저장되어 있고, 실제 실행 화면에서는 images 폴더의
# 로컬 이미지 파일을 우선 사용한다. 이렇게 하면 교수님 PC에서도 이미지가 뜬다.
IMAGE_DIR = os.path.join(BASE_DIR, "images")


def query_db(sql):
    """DuckDB에 연결해서 SQL을 실행하고 결과를 리스트로 반환한다."""
    # with 문을 사용하면 조회가 끝난 뒤 DB 연결이 자동으로 닫힌다.
    with duckdb.connect(DB_PATH) as conn:
        return conn.execute(sql).fetchall()


def make_title(text):
    """조회 결과 영역에 표시할 제목을 만든다."""
    return ft.Text(
        text,
        size=24,
        weight=ft.FontWeight.BOLD,
    )


def make_image(url):
    """DB에서 읽은 이미지 URL을 Flet Image 위젯으로 만든다."""
    if not url:
        return ft.Container()

    # URL 마지막 파일명을 가져와서 images 폴더 안의 파일과 매칭한다.
    # 예: https://.../Marshal_NH.png -> images/Marshal_NH.png
    image_name = os.path.basename(urlparse(url).path)
    local_image_path = os.path.join(IMAGE_DIR, image_name)

    # 로컬 이미지가 있으면 로컬 파일을 사용하고, 없으면 DB에 저장된 URL을 그대로 사용한다.
    image_src = local_image_path if os.path.exists(local_image_path) else url

    return ft.Image(
        src=image_src,
        width=90,
        height=90,
        fit=ft.BoxFit.CONTAIN,
        error_content=ft.Text("이미지 없음", size=12, color=ft.Colors.RED),
    )


def make_card_border():
    """주민/아이템 카드에 사용할 테두리를 만든다."""
    # 현재 사용한 Flet 버전에서는 ft.border.all() 대신 BorderSide를 직접 사용했다.
    side = ft.BorderSide(1, ft.Colors.GREY_300)
    return ft.Border(top=side, right=side, bottom=side, left=side)


def main(page: ft.Page):
    """Flet 앱의 메인 함수이다."""
    page.title = "동물의 숲 보조 서비스"
    page.window_width = 1100
    page.window_height = 760
    page.padding = 24
    page.scroll = ft.ScrollMode.AUTO

    # 버튼을 눌렀을 때 결과가 출력되는 영역이다.
    result_area = ft.Column(
        spacing=14,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    def clear_result(title):
        """기존 조회 결과를 지우고 새 제목을 출력한다."""
        result_area.controls.clear()
        result_area.controls.append(make_title(title))

    def show_error(message):
        """DB 조회 중 오류가 나면 화면에 오류 메시지를 출력한다."""
        result_area.controls.append(
            ft.Text(
                message,
                color=ft.Colors.RED,
                size=16,
                weight=ft.FontWeight.BOLD,
            )
        )
        page.update()

    def show_villagers(e):
        """주민 조회 버튼을 눌렀을 때 Villager 테이블을 조회한다."""
        clear_result("주민 조회")

        try:
            rows = query_db(
                """
                SELECT
                    villager_id,
                    name,
                    species,
                    personality,
                    birthday,
                    catchphrase,
                    photo
                FROM Villager
                ORDER BY villager_id
                """
            )
        except Exception as ex:
            show_error(f"DuckDB 조회 오류: {ex}")
            return

        # 조회된 주민을 한 명씩 카드 형태로 화면에 추가한다.
        for row in rows:
            villager_id, name, species, personality, birthday, catchphrase, photo = row

            result_area.controls.append(
                ft.Container(
                    padding=12,
                    border=make_card_border(),
                    border_radius=8,
                    content=ft.Row(
                        controls=[
                            make_image(photo),
                            ft.Column(
                                controls=[
                                    ft.Text(f"{villager_id}. {name}", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Text(f"종: {species}"),
                                    ft.Text(f"성격: {personality}"),
                                    ft.Text(f"생일: {birthday}"),
                                    ft.Text(f"말버릇: {catchphrase}"),
                                    ft.Text(f"이미지 URL: {photo}", size=12, color=ft.Colors.GREY_700),
                                ],
                                spacing=4,
                                expand=True,
                            ),
                        ],
                        spacing=16,
                    ),
                )
            )

        page.update()

    def show_items(e):
        """아이템 조회 버튼을 눌렀을 때 Item 테이블을 조회한다."""
        clear_result("아이템 조회")

        try:
            rows = query_db(
                """
                SELECT
                    item_id,
                    item_name,
                    category,
                    price,
                    image
                FROM Item
                ORDER BY item_id
                """
            )
        except Exception as ex:
            show_error(f"DuckDB 조회 오류: {ex}")
            return

        # 조회된 아이템을 한 개씩 카드 형태로 화면에 추가한다.
        for row in rows:
            item_id, item_name, category, price, image = row

            result_area.controls.append(
                ft.Container(
                    padding=12,
                    border=make_card_border(),
                    border_radius=8,
                    content=ft.Row(
                        controls=[
                            make_image(image),
                            ft.Column(
                                controls=[
                                    ft.Text(f"{item_id}. {item_name}", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Text(f"카테고리: {category}"),
                                    ft.Text(f"가격: {price}"),
                                    ft.Text(f"이미지 URL: {image}", size=12, color=ft.Colors.GREY_700),
                                ],
                                spacing=4,
                                expand=True,
                            ),
                        ],
                        spacing=16,
                    ),
                )
            )

        page.update()

    def show_join(e):
        """JOIN 조회 버튼을 눌렀을 때 세 개 테이블을 조인해서 조회한다."""
        clear_result("주민-아이템 JOIN 조회")

        try:
            rows = query_db(
                """
                SELECT
                    v.name,
                    v.species,
                    i.item_name,
                    i.category
                FROM Villager v
                LEFT JOIN VillagerItem vi
                    ON v.villager_id = vi.villager_id
                LEFT JOIN Item i
                    ON vi.item_id = i.item_id
                ORDER BY v.villager_id, i.item_id
                """
            )
        except Exception as ex:
            show_error(f"DuckDB JOIN 조회 오류: {ex}")
            return

        # JOIN 결과는 캡처하기 좋게 표 형태로 출력한다.
        table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("주민 이름")),
                ft.DataColumn(ft.Text("종")),
                ft.DataColumn(ft.Text("아이템 이름")),
                ft.DataColumn(ft.Text("카테고리")),
            ],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(name))),
                        ft.DataCell(ft.Text(str(species))),
                        ft.DataCell(ft.Text(str(item_name))),
                        ft.DataCell(ft.Text(str(category))),
                    ]
                )
                for name, species, item_name, category in rows
            ],
        )

        result_area.controls.append(ft.Row([table], scroll=ft.ScrollMode.AUTO))
        page.update()

    # 메인 화면에는 과제 요구사항에 맞게 기능 버튼 3개를 배치했다.
    menu = ft.Row(
        controls=[
            ft.ElevatedButton("주민 조회", icon=ft.Icons.PERSON_SEARCH, on_click=show_villagers),
            ft.ElevatedButton("아이템 조회", icon=ft.Icons.CHECKROOM, on_click=show_items),
            ft.ElevatedButton("주민-아이템 JOIN 조회", icon=ft.Icons.TABLE_VIEW, on_click=show_join),
        ],
        spacing=12,
        wrap=True,
    )

    # 앱의 첫 화면 구성이다.
    page.add(
        ft.Text("동물의 숲 보조 서비스", size=30, weight=ft.FontWeight.BOLD),
        ft.Text("DuckDB에 저장된 주민, 아이템, 주민-아이템 관계 데이터를 조회합니다."),
        menu,
        ft.Divider(),
        result_area,
    )


if __name__ == "__main__":
    ft.app(target=main)
