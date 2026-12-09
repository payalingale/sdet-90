# Count results: 
# takes a list like ["pass", "fail", "pass", "skip", "fail"] and returns how many of each there are.
# Filter tests: 
# takes a list of test names and 
# returns only the ones that start with login_.
# Speed label: 
# takes a test duration in milliseconds and 
# returns "fast" if under 1,000, "ok" if under 5,000, and "slow" otherwise.



def count_results(result:list[str]):
    new_result = dict()
    for res in result:
        if  res in new_result:
            new_result[res] = new_result[res]+1
        else:
            new_result[res] = 1
    return new_result




def filter_test(test:list[str]):
    test_list = []
    for t in test:
        if t.startswith('login_'):
            test_list.append(t)
    return test_list





def speed_label(test_duration:int):
    if test_duration < 1000:
        return 'fast'
    if test_duration < 5000:
        return 'ok'
    return 'slow'

def summarize(results:dict[str,str]):
    statuses =results.values()
    counts = count_results(statuses)
    total = len(results)
    passed = counts.get('pass',0)
    failed = counts.get('fail',0)
    skipped = counts.get('skip',0)
    if total == 0:
        pass_rate = 0.0
    else:
        pass_rate = round((passed / total * 100),2)
    return {'total':total,'passed':passed,'failed':failed,'skipped':skipped,'pass_rate':pass_rate}



print(summarize({"a": "pass", "b": "pass", "c": "fail"}))





# assert count_results(["pass", "fail", "pass", "skip", "fail"]) == {'pass':2,'fail':2,'skip':1}
# assert count_results(["pass", "skip", "pass", "skip", "fail"]) == {'pass':2,'fail':1,'skip':2}
# assert count_results(["pass", "pass", "pass"]) == {'pass':3}
# assert count_results([]) == {}

# assert filter_test(["login_valid", "signup_new", "login_invalid"]) == ['login_valid','login_invalid']
# assert filter_test(["signup_new", "cart_add"]) == []
# assert filter_test(['test_login_flow','Login_valid']) == []

# assert speed_label(999) == "fast"
# assert speed_label(1000) == "ok"
# assert speed_label(4999) == "ok"
# assert speed_label(5000) == "slow"
# assert speed_label(7000) == "slow"

r = {"login": "pass", "signup": "fail", "cart": "pass", "search": "skip", "logout": "pass"}
assert summarize(r) == {"total": 5, "passed": 3, "failed": 1, "skipped": 1, "pass_rate": 60.0}
assert summarize({}) == {"total": 0, "passed": 0, "failed": 0, "skipped": 0, "pass_rate": 0.0}
assert summarize({"a": "fail"}) == {"total": 1, "passed": 0, "failed": 1, "skipped": 0, "pass_rate": 0.0}
assert summarize({"a": "pass", "b": "pass", "c": "fail"})["pass_rate"] == 66.67

print("ALL PASS")