GrayButton is a [button](http://wowprogramming.com/docs/widgets/Button/) class which inherits from [TextButton](TextButton) and provides buttons with constant gray backgrounds, even when not disabled. It does not expose any extra functionality.

![Preview](https://github.com/jaliborc/Sushi-3.0/wiki/Images/GrayButton.png)

### Example
    myButton = SushiGrayButton()
    myButton:SetTip('Reset', 'Click to reset.')
    myButton:SetText('Reset')
    
    myButton:SetCall('OnClick', function(myButton)
    	print("Are you sure you want to reset?")
    end)