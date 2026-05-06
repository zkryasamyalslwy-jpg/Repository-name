
import flet as ft
import requests
import webbrowser

def fetch_anime(query="naruto"):
    try:
        url = f"https://api.jikan.moe/v4/anime?q={query}&limit=12"
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            return r.json()["data"]
    except:
        pass
    return []

def main(page: ft.Page):
    page.title = "Anime APK Ready"
    page.theme_mode = ft.ThemeMode.DARK

    grid = ft.GridView(expand=True, runs_count=2, max_extent=200)
    search = ft.TextField(label="بحث عن أنمي")

    def open_details(anime):
        page.clean()
        page.add(
            ft.Text(anime["title"], size=20),
            ft.Image(anime["images"]["jpg"]["image_url"], height=250),
            ft.ElevatedButton("فتح", on_click=lambda e: webbrowser.open(anime["url"])),
            ft.ElevatedButton("رجوع", on_click=lambda e: home())
        )

    def card(a):
        return ft.Container(
            content=ft.Column([
                ft.Image(a["images"]["jpg"]["image_url"], height=150),
                ft.Text(a["title"])
            ]),
            on_click=lambda e: open_details(a)
        )

    def load(data):
        grid.controls.clear()
        for i in data:
            grid.controls.append(card(i))
        page.update()

    def search_click(e):
        data = fetch_anime(search.value)
        load(data)

    def home():
        page.clean()
        page.add(
            search,
            ft.ElevatedButton("بحث", on_click=search_click),
            grid
        )
        load(fetch_anime())

    home()

ft.app(target=main)
