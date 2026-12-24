class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_products = []
        right_products = []
        left_products.append(1)
        right_products.append(1)
        for i in nums:
            left_products.append(left_products[len(left_products)-1] * i)
        for p in range(len(nums)-1, 0, -1):
            right_products.append(right_products[len(right_products)-1] * nums[p])
        i = 0
        p = len(right_products)-1
        products = []
        while(i < len(left_products) and p >= 0):
            products.append(left_products[i] * right_products[p])
            i += 1
            p -= 1
        
        return products