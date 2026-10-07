Abstract class that implements a click event. Inherits from [Tipped](Tipped).

### Calls
|Name|Description|
|:--|:--|
| OnClick (button [,value]) | Fired when clicked. Provides a value if `:GetValue` is implemented. |
| OnInput ([value]) | Fired when clicked after `OnClick`. |
| OnUpdate | Fired when clicked after `OnInput`. |
