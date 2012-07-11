CallHandler is an abstract class which exposes methods for registering and firing custom widget events. Works much alike the native [SetScript](http://wowprogramming.com/docs/widgets/Frame/SetScript) and [GetScript](http://wowprogramming.com/docs/widgets/ScriptObject/GetScript) methods.

| Name            | Description |
|:----------------|:------------|
| SetCall (event, handler) | Sets the widget's handler method for the event. |
| GetCall(event)     | Returns the widget's handler method for the event. |
| FireCall(event, ...)       | Calls the widget's handler method for the event with the given arguments. Should only be called by the class implementation. |