class Solution {
public:
    vector<int> getOrder(vector<vector<int>>& tasks) {
        priority_queue<pair<int, int>,
                       vector<pair<int, int>>,
                       greater<pair<int, int>>> minHeap;

        vector<int> res;
        long long time = 0;
        int i = 0, n = tasks.size();
        vector<vector<int>> jobs;

        for (int i = 0; i < n; i++) {
            jobs.push_back({tasks[i][0], tasks[i][1], i});
        }
        sort(jobs.begin(), jobs.end());

        while (res.size() < n) {
            if (minHeap.empty() && time < jobs[i][0]) {
                time = jobs[i][0];
            }

            while (i < n && jobs[i][0] <= time) {
                minHeap.push({jobs[i][1], jobs[i][2]});
                i++;
            }

            auto [proc, idx] = minHeap.top();
            minHeap.pop();
            time += proc;
            res.push_back(idx);
        }

        return res;
    }
};