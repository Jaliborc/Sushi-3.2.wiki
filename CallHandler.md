CallHandler is an abstract class which exposes methods for registering and firing custom widget events. Works much alike the native [SetScript](http://wowprogramming.com/docs/widgets/Frame/SetScript) and [GetScript](http://wowprogramming.com/docs/widgets/ScriptObject/GetScript) methods.

CallHandler is also the core class of Sushi, providing initialization functionality to all other classes under the hood.

### Methods
|Name|Description|
|:--|:--|
| SetCall (event, handler)|Sets the widget's handler function for the event.|
| GetCall (event)|Returns the widget's handler function for the event.|
| FireCall (event, ...)|Calls the widget's handler function for the event with the given arguments. Should only be called by the class implementation (private method).|

### Example
    someWidget:SetCall("OnTextChanged", function(self, text)
    	print("Text changed to:", text)
    end)
    
    someWidget:FireCall("OnTextChanged", "Banana")
    // Text changed to: Banana