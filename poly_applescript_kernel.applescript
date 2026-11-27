-- AppleScript has no sin(); use the shell's awk for the maths (macOS).
set out to ""
repeat with i from 0 to 20
  repeat with j from 0 to 20
    set x to (i - 10) * 0.3
    set y to (j - 10) * 0.3
    set z to do shell script "awk 'BEGIN{printf \"%.4f\", sin(sqrt(" & x & "^2+" & y & "^2))}'"
    set out to out & (round (x * 10)) / 10 & "," & (round (y * 10)) / 10 & "," & z & linefeed
  end repeat
end repeat
return out
