CallHandler is an abstract class which exposes methods for registering and firing custom widget events. Works much alike the native [SetScript](http://wowprogramming.com/docs/widgets/Frame/SetScript) and [GetScript](http://wowprogramming.com/docs/widgets/ScriptObject/GetScript) methods.

### Methods
| Name            | Description |
|:----------------|:------------|
| SetCall (event, function) | Sets the widget's handler function for the event. |
| GetCall(event)     | Returns the widget's handler function for the event. |
| FireCall(event, ...)       | Calls the widget's handler function for the event with the given arguments. Should only be called by the class implementation (private method). |

### Example
    someWidget:SetCall("OnTextChanged", function(self, text)
      print("Text changed to:", text)
    end)

    someWidget:FireCall("OnTextChanged", "Banana")
    // Text changed to: Banana