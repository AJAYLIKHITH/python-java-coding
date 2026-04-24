# def findMedianSortedArrays(nums1, nums2):
#         marr=[]
#         marr.extend(nums1)
#         marr.extend(nums2)
#         marr=sorted(marr)
#         print(marr)
#         l=len(marr)
#         if l%2==0:
#             return (marr[(l//2)-1]+marr[(l//2)])/2
#         else:
#             return marr[(l//2)]        
        
# print(findMedianSortedArrays([1,2],[3,4]))
# 