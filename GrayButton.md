GrayButton is a [button](https://wow.gamepedia.com/Widget_API#Button) class which inherits from [RedButton](RedButton) and provides buttons with constant gray backgrounds, even when not disabled. It does not expose any extra functionality.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/GrayButton.png)

### Example
````lua
local gray = LibStub('Sushi-3.1').GrayButton()
gray:SetTip('Reset', 'Click to reset.')
gray:SetText('Reset') 
gray:SetCall('OnClick', function(gray)
  print("Are you sure you want to reset?")
end)
````