import wx

class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(300, 200))

        panel = wx.Panel(self)
        self.button = wx.Button(panel, label="Clique aqui", pos=(100, 50))
        self.Bind(wx.EVT_BUTTON, self.on_click, self.button)

        self.Centre()
        self.Show()

    def on_click(self, event):
        wx.MessageBox("Você clicou no botão!", "Informação", wx.OK | wx.ICON_INFORMATION)

class MyApp(wx.App):
    def OnInit(self):
        frame = MyFrame(None, "Exemplo wxPython")
        return True

if __name__ == "__main__":
    app = MyApp()
    app.MainLoop()