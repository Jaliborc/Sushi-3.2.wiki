ButtonBase is an abstract class which provides methods and calls (events) useful for most button and checkbutton Sushi classes. Inherits from [TipOwner](TipOwner).

### Methods
|Name|Description|
|:--|:--|
| SetDisabled (disabled)|Sets whether the frame is disabled.|

### Calls
|Name|Description|
|:--|:--|
| OnClick, OnInput, OnUpdate|Fired when the widget is clicked.|

### Example
    # Example
    someWidget:SetDisabled(true)
    // same as someWidget:Disable()
    
    someWidget:SetDisabled(false)
    // same as someWidget:Enable()