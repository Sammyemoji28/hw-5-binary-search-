
arrayList = [0,1,2,4,5,6,7]

status = False

low = 0
high = len(arrayList) - 1

while low <= high:
    mid = (high + low)//2
    if mid == arrayList[mid]:
        low = mid + 1
    else:
        high = mid - 1
    
print(f"The missing number is {low}")
    