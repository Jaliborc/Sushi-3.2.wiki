TipOwner is an abstract class which exposes methods for providing mouse-over widget tooltips. Inherits from the [CallHandler](CallHandler) class.

### Methods
|Name|Description|
|:--|:--|
| SetTip (h1, p)|Sets the header and body of the tooltip. Both arguments are optional and, if simultaneously set to false or nil, no tooltip will be shown. |
| GetTip ()|Returns the tooltip's header and body.|

### Example
    # Example
    someWidget:SetTip("Hello World!", "This is an hello world.")
    // On mouse-over, displays a tooltip with both header and body text
    
    someWidget:SetTip("Hello World!")
    // On mouse-over, displays a tooltip only with a header
    
    someWidget:SetTip(nil, "This is an hello world.")
    // On mouse-over, displays a tooltip only with body text
    
    someWidget:SetTip(nil)
    // No tooltip is shown