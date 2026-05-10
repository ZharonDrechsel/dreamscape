    # def dump_stack(self, stack: QStackedWidget, label: str = "Stack"):
    #     print(f"\n{label}: Total Pages = {stack.count()}")
    #     for i in range(stack.count()):
    #         widget = stack.widget(i)
    #         name = getattr(widget, 'objectName', lambda: "(Unnamed)")()
    #         print(f"  Index {i}: {type(widget).__name__} | Name: {name}")

    # def traceable_setCurrentWidget(self,stack, widget):
    #     print(f"[DEBUG] Attempting to setCurrentWidget on: {stack.objectName()} ({type(stack).__name__})")
    #     if stack.indexOf(widget) == -1:
    #         print(f"[ERROR] Widget not in {stack.objectName()} — type: {type(widget).__name__}")
    #     stack.setCurrentWidget(widget)
