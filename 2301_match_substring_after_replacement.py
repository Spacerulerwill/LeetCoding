from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mapping = defaultdict(set)
        for old, new in mappings:
            mapping[old].add(new)

        n = len(s)
        for start in range(len(s) - len(sub) + 1):
            for idx, sub_char in enumerate(sub):
                s_char = s[start + idx]
                if sub_char != s_char and s_char not in mapping[sub_char]:
                    break
            else:
                return True
        return False


if __name__ == "__main__":
    solution = Solution()
    assert (
        solution.matchReplacement(
            "fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]]
        )
        == True
    )
    assert solution.matchReplacement("fooleetbar", "f00l", [["o", "0"]]) == False
    assert (
        solution.matchReplacement(
            "Fool33tbaR",
            "leetd",
            [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
        )
        == True
    )
    assert (
        solution.matchReplacement(
            "eeeegeeeegeeeegeeeegeeeegeeeegeeeeg",
            "eeeee",
            [
                ["e", "a"],
                ["e", "b"],
                ["e", "c"],
                ["e", "d"],
                ["e", "f"],
                ["e", "h"],
                ["e", "i"],
                ["e", "j"],
                ["e", "k"],
                ["e", "l"],
                ["e", "m"],
                ["e", "n"],
                ["e", "o"],
                ["e", "p"],
                ["e", "q"],
                ["e", "r"],
                ["e", "s"],
                ["e", "t"],
                ["e", "u"],
                ["e", "v"],
                ["e", "w"],
                ["e", "x"],
                ["e", "y"],
                ["e", "z"],
                ["e", "0"],
                ["e", "1"],
                ["e", "2"],
                ["e", "3"],
                ["e", "4"],
                ["e", "5"],
                ["e", "6"],
                ["e", "7"],
                ["e", "8"],
                ["e", "9"],
                ["g", "a"],
                ["g", "b"],
                ["g", "c"],
                ["g", "d"],
                ["g", "f"],
                ["g", "h"],
                ["g", "i"],
                ["g", "j"],
                ["g", "k"],
                ["g", "l"],
                ["g", "m"],
                ["g", "n"],
                ["g", "o"],
                ["g", "p"],
                ["g", "q"],
                ["g", "r"],
                ["g", "s"],
                ["g", "t"],
                ["g", "u"],
                ["g", "v"],
                ["g", "w"],
                ["g", "x"],
                ["g", "y"],
                ["g", "z"],
                ["g", "0"],
                ["g", "1"],
                ["g", "2"],
                ["g", "3"],
                ["g", "4"],
                ["g", "5"],
                ["g", "6"],
                ["g", "7"],
                ["g", "8"],
                ["g", "9"],
            ],
        )
        == False
    )
    assert (
        solution.matchReplacement(
            "6twu7otvh677372m6r7u0aa9sr7xkchqmd44ij8wjeq82hsgaesckty82b6u3unz0uieko10a3",
            "6twu7otvh677372m6r7u0a495r7xkchqmd44ij8wjeq82h5gaesckty82b6u3unz0ulekol0",
            [["l", "i"], ["5", "s"], ["l", "1"], ["4", "a"]],
        )
        == True
    )
    print(
        solution.matchReplacement(
            "bmyrt0000xiin6wwkk9qfl6713kfuavayd2xvlir2wv7kttiifvjjl1rls67ogmri6z40scwdfmyviiue9znoqrcgyaiwlg3d207ps9fkc2u6jox5lhuazq16vyr0ow22t3i7frml2jkhe8ekl500til0y0jc3a3q2557zpuld3eyvu2w5pfyi2kihrdocj8zvjr3ghyv6mb0pzyv9ydiy3yk6jttdmsig40bxk2auqaqe41m8vya1sehftchf9ot69stauz3ncui5dx0pe879o3obw1ko0w9wrh3jsps7e4n2zb5sdj20xtvhe2wcplkigzeogo20mt1oczbdab1q9hq74nwfgntnugj4agws7200bpfdg30bthpryyyw5v79kzou404s3mbs7rcqjnhru11opxu79djd06khm7desb1e63z6kr6u1183tv9o1aovy5x68sdh3xq7q3u3ajob4zj8rodbwuxoazbddtejlu8q0ca43p8ioinpmuu630hvn0xq6n2swyzgsq78zwqjxeqxnfgumb06bu8ul230q8cguw894wptnpkqzy5rrpcdltgi78rmryfdtaqem49b3vvei15wyob3xhqp7fo6o33cv83r7q6owx6g4q64fluyvzy4ibhurct4ph5lscnj63rlblg79ixaqrzcd96bhefakren0tvq8f9jflx89rc797tk4hkcpzdlrr27cjxy23l43wa94x0n2vp8tycdwtfci5p4k3odfiolmwjb5fxpt4mmh930onljslkbftk3ucayfvvmn8tfxwsf93upd1xuzfteqy45kvfz4tnfd141fxkgluway9qk3fbohz4l0um0zf68blscp5tmirz2v5z2m6kkeki2pu5aqieyx6e2wh6jc07l5qttpnp5u4d4bk2gw44dugaoumkprcsczbczwsroug0e2h63ets78qf4xdoe9yiteewjw6908t2joatdv5gg8708choe0p7cvxrdrxhwuuwnnsuiuptf5ff2dt8uvt3ciuub0gczr8e56vdrwinp660az9d6nt733q7uccs54niu3y7sd7oag8rmneacxwglu5ryiscdwcf06hyqhyhm28onvf9wrs5w4o8knd4k050wh3qbetld2bjfzql6w13nrpajfkdufpzxh2id5j34jvr3azv556a6wz3kza8mjxdyp9q2y6v56r9bu6maj0esb5mxmvworvkgf5ikz6jxrh2v5b2hk970sge1man7smipk9ddrqwcezlzyxm8emgtgr35td6yzya4buyk67b5epn4rnpyn8letmx0wy3v0124a39oeic248py738jworlyhfndin4bbtgbqo7fdlte4zbtv0cncsp09wbiccdmr2cenvtfgauprpuc8",
            "yk6n8tdmei549bdkqaz8aqr4hv8jvahsrfftchf1o869s8az7knczi5md93r879okobw1ko9w1w1h3jepe7r4u2zb5ednq0dtjhr23c3lkigzrogoq0m81oczbmab181f874n3fgntuugn4ag3e7200b3am539b8f31vyyw5jp187ou404e3vbe71c8nuhru11o3xzp1dnd04khv7mrsbhe6374kr6zhh0k8j1ohaovv5d68edh3dq7qkukajob4zn81odbwuxoazbdmtenlz0q0ca4kp8noiupmuu4k9fvu0xq6n2s3yz5s8p8z38nxr8xnf5umb96bu0utqk9q8c5z30943ptu3k87y51r3cdt85np0rv1vad8a8rm41b3jjrn153vob3dhqp7ao4okkcv03r7q6owd454844fluyvzy4ibfz1c84ph5lecnn4krlbl5p9ixa81zcd96bfrfak1rn08jq0f1nfld01rcp9p8k4fkc37dtrr2pcndvq3l433a94d9nqjp88ycdwtfci5p4kkomaiolm3nb5adp84mvh939ontnslkbftk3ucavfvjmn08axwef13u3mhxz7fteqv45kjfz48uad141fdkgluway1qk3fbof74t0um0zf68blec358mnr7qv572m688e8n2pu5a8iryd6r2wh6nc07l58tt3n35u4d4b8q5w44mzgaouv831ceczbcz3srozg9eqh63etsp8qa4xdor9viteewn36100t2noatdj5558790cfor03pcvxrm1dhwzuwuusznup8a5aa2d80zjt3cnzub9gc710e54vd13nnp669a71m6n8pk387zccs54niu3y7ed7oag01muracxw5tu51yiecmwcf06hv8hyfm20oujf1w1s534o8knd4k950whk8betlm2bja7qt63h3n13ajakdua3zxh2nd5j34nvr3azv554a6wzkk7a8vnddy39qqv6v5611bu6vaj0eeb5vdmv3orj8gf5ik74jdrf2v5b2hk9p0sge1vaupevn381dd183crzl7ydm0rmgt51k58d4y7ya4bzvk47b5e3n41n",
            [
                ["5", "j"],
                ["m", "8"],
                ["r", "y"],
                ["g", "y"],
                ["8", "t"],
                ["4", "6"],
                ["6", "p"],
                ["g", "z"],
                ["i", "u"],
                ["o", "q"],
                ["l", "w"],
                ["w", "7"],
                ["d", "3"],
                ["3", "r"],
                ["3", "p"],
                ["p", "k"],
                ["8", "q"],
                ["m", "d"],
                ["x", "0"],
                ["a", "f"],
                ["j", "n"],
                ["b", "m"],
                ["b", "s"],
                ["9", "x"],
                ["5", "r"],
                ["e", "3"],
                ["7", "z"],
                ["7", "i"],
                ["0", "i"],
                ["x", "k"],
                ["2", "v"],
                ["k", "h"],
                ["f", "y"],
                ["9", "0"],
                ["h", "9"],
                ["1", "r"],
                ["t", "l"],
                ["q", "3"],
                ["8", "k"],
                ["n", "j"],
                ["u", "8"],
                ["f", "h"],
                ["w", "3"],
                ["3", "n"],
                ["b", "n"],
                ["k", "3"],
                ["f", "x"],
                ["h", "1"],
                ["n", "i"],
                ["q", "7"],
                ["v", "m"],
                ["0", "u"],
                ["1", "9"],
                ["d", "s"],
                ["p", "7"],
                ["5", "y"],
                ["j", "v"],
                ["5", "g"],
                ["7", "e"],
                ["z", "u"],
                ["u", "n"],
                ["0", "8"],
                ["l", "s"],
                ["v", "y"],
                ["q", "2"],
                ["d", "x"],
                ["e", "s"],
                ["3", "w"],
                ["r", "e"],
            ],
        )
    )
