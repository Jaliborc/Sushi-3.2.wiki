Abstract class that implements a click event. Inherits from [Tipped](Tipped).

### Calls
|Name|Description|
|:--|:--|
| OnClick(mouseButton [,value]) | Fired when clicked. Provides a value if `:GetValue` is implemented. |
| OnInput([value]) | Fired when a clicked after `OnClick`. |
| OnUpdate | Fired when a clicked after `OnInput`. |