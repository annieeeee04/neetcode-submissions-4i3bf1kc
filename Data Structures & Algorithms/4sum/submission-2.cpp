class Solution {
public:
    vector<vector<int>> fourSum(vector<int>& nums, int target) {
        sort(nums.begin(), nums.end());
        vector<vector<int>> out;
        vector<int> path;

        function<void(int, long long, int)> backtrack =
            [&](int i, long long total, int remaining) {
            if (remaining == 0) {
                if (total == target) out.push_back(path);
                // always stop here, even if the sum is wrong
                return;
            }
            for (int j = i; j < (int)nums.size(); j++) {
                // skip a duplicate value at the same level
                if (j > i && nums[j] == nums[j - 1]) continue;
                path.push_back(nums[j]);
                backtrack(j + 1, total + nums[j], remaining - 1);
                path.pop_back();
            }
        };
        backtrack(0, 0, 4);
        return out;
    }
};