Callable is an abstract class which exposes methods for registering and firing custom widget events. Works much alike the native [SetScript](http://wowprogramming.com/docs/widgets/Frame/SetScript) and [GetScript](http://wowprogramming.com/docs/widgets/ScriptObject/GetScript) methods.

Callable also happens to be one of the most core classes of Sushi, and most other classes derive from it.

### Methods
|Name|Description|
|:--|:--|
| SetCall (event, handler)| Sets the widget's handler function for the event. |
| GetCalls (event)| Returns the widget's handler functions for the event. |
| FireCalls (event, ...)| Calls the widget's handler functions for the event with the given arguments. Generally, should only be called by the class implementation.|

### Example

````lua
someWidget:SetCall("OnTextChanged", function(self, text)
	print("Text changed to:", text)
end)

someWidget:FireCalls("OnTextChanged", "Banana")
// Text changed to: Banana
````