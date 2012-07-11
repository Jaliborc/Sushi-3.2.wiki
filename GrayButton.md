GrayButton is a button class which inherits from [TextButton](TextButton) and provides a button with a constant gray background, even if not disabled. It does not expose any extra functionality.

### Example
    # Example
    myButton = SushiGrayButton()
    myButton:SetPoint('TopRight')
    myButton:SetText('Reset')
    
    myButton:SetCall('OnClick', function(myButton)
    	print("Are you sure you want to reset?")
    end)