from dataclasses import field
import flet as ft

@ft.control
class CalcButton(ft.Button):
    expand: int = field(default_factory=lambda: 1)


@ft.control
class DigitButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.WHITE_24
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.ORANGE
    color: ft.Colors = ft.Colors.WHITE


@ft.control
class ExtraActionButton(CalcButton):
    bgcolor: ft.Colors = ft.Colors.BLUE_GREY_100
    color: ft.Colors = ft.Colors.BLACK


@ft.control
class CalcApp(ft.Container):
    def init(self):
        self.width = 350
        self.bgcolor = ft.Colors.BLACK
        self.border_radius = ft.BorderRadius.all(20)
        self.padding = 20
        self.result = ft.Text(value="0", size=20, color=ft.Colors.WHITE)
        self.content = ft.Column(
            controls=[
                ft.Row(controls=[self.result], alignment=ft.MainAxisAlignment.END),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="AC"),
                        ExtraActionButton(content="+/-"),
                        ExtraActionButton(content="%"),
                        ExtraActionButton(content="÷"),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="7"),
                        ExtraActionButton(content="8"),
                        ExtraActionButton(content="9"),
                        ExtraActionButton(content="*"),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="4"),
                        ExtraActionButton(content="5"),
                        ExtraActionButton(content="6"),
                        ExtraActionButton(content="-"),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="1"),
                        ExtraActionButton(content="2"),
                        ExtraActionButton(content="3"),
                        ExtraActionButton(content="+"),
                    ]
                ),
                ft.Row(
                    controls=[
                        ExtraActionButton(content="0", expand=2),
                        ExtraActionButton(content="."),
                        ExtraActionButton(content="="),
                    ]
                ),   
            ]
        )


def main(page: ft.Page):
    page.title = "Appleの電卓のパクリ"

    calc = CalcApp()

    page.add(calc)
        

if __name__ == "__main__":
    ft.run(main)