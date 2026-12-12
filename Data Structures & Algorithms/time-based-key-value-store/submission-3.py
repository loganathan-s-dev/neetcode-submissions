class TimeMap:

    def __init__(self):
        self.key_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.key_map[key] = self.key_map.get(key, {})
        self.key_map[key][timestamp] = value
    
    def binarySearch(self, nums, l, r, target):
        print(nums, target)
        less = float('-inf')
        while(l<=r):
            mid = (r-l)//2+l
            if target < nums[mid]:
                r = mid-1
            else:
                if nums[mid] > less:
                    less = nums[mid]
                l = mid+1
        return less if less != float('-inf') else -1

    def get(self, key: str, timestamp: int) -> str:
        if key in self.key_map and timestamp in self.key_map[key]:
            return self.key_map[key][timestamp]
        elif key in self.key_map and self.key_map[key]:
            print(self.key_map[key], timestamp)
            timestampList = list(self.key_map[key].keys())
            timestampList.sort()
            lessthan_need = self.binarySearch(timestampList, 0, len(timestampList)-1, timestamp)
            if lessthan_need >= 0:
                return self.key_map[key][lessthan_need]
            else:
                return ""
        else:
            return ""
            
        
