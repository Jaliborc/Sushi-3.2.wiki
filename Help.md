HelpButton is a [button](https://wow.gamepedia.com/Widget_API#Button) class which inherits from [Clickable](Clickable) and provides buttons with a question mark appearance. It does not expose any additional API.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/HelpButton.png)

### Example
````lua
local help = LibStub('Sushi-3.1').HelpButton()
help:SetTip('Help', 'Looking for help? Then press this button!')
help:SetPoint('TopRight')
help:SetCall('OnClick', function(myButton)
  print("You've just asked for help.")
end)
````