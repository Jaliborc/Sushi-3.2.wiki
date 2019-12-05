TextButton is a [button](https://wow.gamepedia.com/Widget_API#Button) class which inherits from [TextedClickable](TextedClickable).  
It does not provide any additional API.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/TextButton.png)

### Example
````lua
local red = LibStub('Sushi-3.1').RedButton()
red:SetLabel('Bacon')
red:SetSmall(true)
red:SetCall('OnClick', function(red, mouseButton)
  print("You've just ordered some small bacon.")
end)
````