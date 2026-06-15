class Solution:
    def search(self, arr, l, h, key):

        while l <= h:
            mid = (l + h) // 2

            if arr[mid] == key:
                return mid

            if arr[l] <= arr[mid]:
                if arr[l] <= key < arr[mid]:
                    h = mid - 1
                else:
                    l = mid + 1
            else:
                if arr[mid] < key <= arr[h]:
                    l = mid + 1
                else:
                    h = mid - 1

        return -1