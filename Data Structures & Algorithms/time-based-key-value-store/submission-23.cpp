class TimeMap {
    unordered_map<string, vector<pair<int, string>>> cache;
    
public:
    TimeMap() {}
    
    void set(string key, string value, int timestamp) {
        cache[key].push_back({timestamp, value});
    }
    
    string get(string key, int timestamp) {
        // find() so a missing key is not inserted
        auto it = cache.find(key);
        if (it == cache.end()) return "";
        auto& vals = it->second;
        int l = 0, r = (int)vals.size() - 1;
        while (l <= r) {
            int mid = l + (r - l) / 2;
            if (vals[mid].first <= timestamp) l = mid + 1;
            else r = mid - 1;
        }
        // r = last index with time <= timestamp, -1 if none
        return r >= 0 ? vals[r].second : "";
    }
};
