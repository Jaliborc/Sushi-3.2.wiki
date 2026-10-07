Callable is an abstract class which exposes methods for registering and firing custom frame events. Calls works much alike the native [SetScript](https://warcraft.wiki.gg/wiki/API_ScriptObject_SetScript) and [GetScript](https://warcraft.wiki.gg/wiki/API_ScriptObject_GetScript) methods, except multiple handlers are supported for a single event. Registered handlers are cleared on `:Release`.

Callable also happens to be one of the most core classes of Sushi, and most other classes derive from it. Hence, many classes will display a list of _call events_ in their documentation.

### Methods
|Name|Description|
|:--|:--|
| SetCall (event, handler [,index])| Sets the widget's handler function for the event. If `index` is provided, an existing handler is replaced. |
| GetCall (event [,index])| Returns a handler function for the event. |
| GetCalls (event)| Returns the list of handler functions for the event. |
| FireCalls (event, ...)| Calls the widget's handler functions for the event with the given arguments. Generally, should only be called by the class implementation.|

### Example

````lua
someFrame:SetCall("OnTextChanged", function(self, text)
	print("Text changed to:", text)
end)

someFrame:FireCalls("OnTextChanged", "Banana")
-- Text changed to: Banana
````
