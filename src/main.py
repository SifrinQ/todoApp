import flet as ft


def main(page: ft.Page) -> None:
    """Set up the page and center the MenuBar."""
    
    page.title = "Todo App"
    counter = ft.Text("0", size=50, data=0)

    page.window.width = 400
    page.window.height = 700
    page.window.resizable = False

    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Column(
                expand=True,
                alignment=ft.MainAxisAlignment.END,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Row(
                        expand=True,
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            counter
                        ]
                    ),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.Container(
                                padding=ft.padding.only(bottom=10),
                                content=ft.Row(
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    controls=[
                                        ft.IconButton(icon=ft.Icons.TEXT_SNIPPET_OUTLINED),
                                        ft.IconButton(icon=ft.Icons.ADD),
                                        ft.IconButton(icon=ft.Icons.DELETE_OUTLINE),
                                    ]
                                )
                            )
                        ]
                    ),    
                ]
            )
        )
    )


ft.run(main)
