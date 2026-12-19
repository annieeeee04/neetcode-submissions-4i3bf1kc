class Solution {
public:
    bool canPartitionKSubsets(vector<int>& nums, int k) {
        int total = accumulate(nums.begin(), nums.end(), 0);
        if (total % k != 0) 
            return false;
        
        int target = total / k;
        vector<int> subset(k, 0);

        function<bool(int)> backtrack = [&](int i) -> bool {
            if (i == nums.size())
                return true;
            
            int x = nums[i];
            unordered_set<int> seen;
            for (int j=0; j < k; j++) {
                if (seen.count(subset[j])) {
                    continue;
                }
                seen.insert(subset[j]);
                
                if (x + subset[j] <= target) {
                    subset[j] += x;
                    if (backtrack(i+1))
                        return true;
                    subset[j] -= x;
                }
            }
            return false;
        };

        return backtrack(0);
    }
};