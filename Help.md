HelpButton is a [button](https://warcraft.wiki.gg/wiki/Widget_API#Button) class which inherits from [Clickable](Clickable) and provides buttons with a question mark appearance. It does not expose any additional API.

### Example
````lua
local help = LibStub('Sushi-3.2').HelpButton()
help:SetTip('Help', 'Looking for help? Then press this button!')
help:SetPoint('TopRight')
help:SetCall('OnClick', function(myButton)
  print("You've just asked for help.")
end)
````
