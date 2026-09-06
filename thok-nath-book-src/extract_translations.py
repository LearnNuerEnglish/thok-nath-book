import json

# Your complete book JSON data
book_data = {
  "units": [
    {
      "number": 1,
      "title": "Everyday Life",
      "local_title": "Tëk Ciaŋ Ciaŋ",
      "lessons": [
        {
          "number": 1,
          "title": "Have a Nice Candy!",
          "emoji": "🍬",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Jock", "side": "a", "en": "Hey Nyagoa, where are you going?", "nu": "Ɣëy Nyagɔaa, Ji̱n wi̱i̱ ni̱kä?"},
                {"s": "Nyagoa", "side": "b", "en": "I am going to the department store. I want to buy a toy and some candy.", "nu": "Ɣän wa̱a̱ kä thuk ko̱kä. Ɣän göörä kök kɛ duŋ ŋarä gan kɛnɛ alawani̱."},
                {"s": "Jock", "side": "a", "en": "How much money do you have?", "nu": "Ji̱n ti̱i̱ kɛ yio̱w da̱ŋ di̱?"},
                {"s": "Nyagoa", "side": "b", "en": "I have 10 dollars.", "nu": "Ɣän ta̱a̱ kɛ yio̱w da̱ŋ wäl."},
                {"s": "Jock", "side": "a", "en": "Are you going to buy a lot of candy?", "nu": "Wi̱i̱ kɔk kɛ alawani̱ ti̱ ŋuan?"},
                {"s": "Nyagoa", "side": "b", "en": "Yes, I am. I want to share my candy with you.", "nu": "Ɣää, wa̱a̱ kɔk. Ɣän göörä ɣöö bä alawani̱ nyuak kɛ ji̱ kɛɛl."},
                {"s": "Jock", "side": "a", "en": "I like you, Nyagoa. You are nice.", "nu": "Ɣän nhɔakä nyinku Nyagɔaa. Ɛ ji̱n ram mi̱ gɔaa."}
              ]
            }
          ],
          "discussion": [
            {"en": "What things can you share with your friends?", "nu": "Kɛ ŋuni̱ deri̱ nyuaak kɛɛl kɛ mäthni̱ku?"},
            {"en": "Who do you share things with?", "nu": "Ɛ ŋa la nyuaak yiɛn ŋɔak kɛɛl?"},
            {"en": "What can you buy at the department store?", "nu": "Ɛ ŋu mi deri̱ kɔk kä thuk ko̱kä?"}
          ]
        },
        {
          "number": 2,
          "title": "Cute Things",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Nyaluak", "side": "a", "en": "Your bookbag is very cute, Nyajuok!", "nu": "Ro̱o̱m-buɔkni̱ ku gɔaa ɛ ɛlɔ̱ŋ, Nyajuɔk!"},
                {"s": "Nyajuok", "side": "b", "en": "Thank you. I like it too. My mother likes to give me cute things.", "nu": "Ci̱ lɔcdä tɛɛth. Ɣän nhɔakä jɛ bä. Maar nhɔkɛ ɣöö mocɛ ɣä ti gɔw."},
                {"s": "Nyaluak", "side": "a", "en": "My mother likes to give me cute things, too.", "nu": "Maar nhɔkɛ ɣöö mocɛ ɣä ŋɔak ti gɔw, bäni."},
                {"s": "Nyajuok", "side": "b", "en": "I know. Your dress is very cute.", "nu": "Ɣän ŋa̱cä jɛ. Luɔ̱t du ɛ mi̱ ɛ gɔaa ɛlɔ̱ŋ."},
                {"s": "Nyaluak", "side": "a", "en": "Thank you. I like it too!", "nu": "Ci̱ lɔcdä tɛɛth. Ɣän nhɔakä jɛ bä!"}
              ]
            }
          ],
          "discussion": [
            {"en": "What do you think is cute?", "nu": "Ɛ ŋu mi cari̱ i̱ gɔaa ɔ?"},
            {"en": "Do you like to wear cute clothes?", "nu": "Ji̱n la nhɔki̱ ja̱l kɛ bienyni̱ ti̱ gɔw."},
            {"en": "What animals are cute?", "nu": "Kɛ le̱y tin kiɛn gɔw tɔ̱?"}
          ],
          "patterns": [
            {"en": "I want to go to the market.", "nu": "Ɣän göörä wä kä thuk-ko̱kä."},
            {"en": "The doctor and the teacher are in the car.", "nu": "Ki̱m kɛnɛ ŋi̱i̱c ɛ ji thuɔ̱rbiɛɛl."},
            {"en": "There is a big book in the classroom.", "nu": "Tëkɛ bok mi̱ di̱i̱t mi te rɛy duëël-ŋi̱i̱cä."},
            {"en": "My cat likes to sit on the bed.", "nu": "Nyaawdä nhɔkɛ nyuur wi̱i̱ dhaŋä."},
            {"en": "Hi Nyamal. Your dress is very cute.", "nu": "Malɛ Nyɛmal. Luɔ̱tdu ɛ gɔaaɛ ɛlɔ̱ŋ."},
            {"en": "You can see animals in a zoo.", "nu": "Deri̱ le̱y tin te gua̱a̱th-leeyni̱ nɛn."}
          ]
        },
        {
          "number": 3,
          "title": "At the Drugstore",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Dad", "side": "a", "en": "What’s wrong, Tang?", "nu": "Ɛ ŋu la riɛk ɔ, Taŋ?"},
                {"s": "Tang", "side": "b", "en": "I feel sick. Ugghh...", "nu": "Mocɛ ɣä jue̱y. ääggɣɣ..."},
                {"s": "Dad", "side": "a", "en": "That’s too bad.", "nu": "Ɛn nɔmɔ jiäkɛ ɛlɔ̱ŋ."},
                {"s": "Tang", "side": "b", "en": "I want to go to the drugstore. I want to buy medicine. I want to go right now.", "nu": "Ɣän göörä wä gua̱a̱th ko̱kä wal. Ɣän göörä kök kɛ wäl. Ɣän göörä wä niɛ tämɛ."},
                {"s": "Dad", "side": "a", "en": "Do you want me to go with you?", "nu": "Go̱o̱ri̱ ɣöö wa̱a̱ kɛɛl kɛ ji̱?"},
                {"s": "Tang", "side": "b", "en": "Yes, please!", "nu": "Ɣää, ku läŋni̱ ji̱!"}
              ]
            }
          ],
          "discussion": [
            {"en": "What is wrong with Tang?", "nu": "Ɛ ŋu mi la riɛk Taŋ ɔ?"},
            {"en": "Where does Tang want to go?", "nu": "Taŋ go̱o̱rɛ wä ni̱kä?"},
            {"en": "What can you see in a drugstore?", "nu": "Ɛ ŋu mi deri̱ nɛn gua̱a̱th ko̱kä wal?"},
            {"en": "When do you take medicine?", "nu": "Ɛ gua̱a̱th indiɛn la mäth kɛ ji̱ kɛ wal?"}
          ],
          "patterns": [
            {"en": "I want to go to school.", "nu": "Ɣän göörä wä duel-gɔ̱rä."},
            {"en": "There is a big board in the classroom.", "nu": "Te thuburɛ mi di̱i̱t rɛy kilɛthä"},
            {"en": "The dog likes to sit on the bed.", "nu": "Ji̱o̱k la nhɔkɛ nyuur wi̱i̱ dhaŋä."},
            {"en": "My brother is in Maiwut.", "nu": "Dämaar jaa kä Maiwut."},
            {"en": "I want to buy some milk.", "nu": "Ɣän göörä kɔk kɛ cak."},
            {"en": "You can see monkeys in a zoo.", "nu": "Ji̱n deri̱ gɔakni̱ nɛn gua̱th le̱e̱ni̱."},
            {"en": "Hi Nyanhial. Your hat is very cute.", "nu": "Nyɛnhial Maalɛ, kum du gɔaa ɛ ɛlɔ̱ŋ."}
          ]
        },
        {
          "number": 4,
          "title": "Favorite Sport",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Jal","side": "a","en": "Hi, Duop. What is your favorite sport?", "nu":"Malɛ, Duɔ̱p. Ŋar in la nhɔki̱ ɛlɔ̱ŋ ɛ ŋar ŋu?"},
                {"s": "Duop","side": "b","en": "Hi, Jal. My favorite sport is soccer. I play soccer with my friends.", "nu":"Malɛ, Jal. Ŋar in la nhɔakä ɛlɔ̱ŋ ɛ kurɛ ci̱ökä?"},
                {"s": "Jal","side": "a","en": "I like basketball. I play basketball with my friends.", "nu":"La nhɔakä ni̱ kurɛ piɛny. La ɣän ɛ ŋar kɛ kurɛ piɛny kɛ mäthni̱ kä."}, 
                {"s": "Diew","side": "b","en": "I like tennis. I play tennis with my friends.", "nu":"La nhɔakä ni̱ tɛnith. La ɣän ɛ ŋar kɛ tɛnith kɔnɛ mäthni̱ kä." },
                {"s": "Jal","side": "a","en": "I like soccer. I play soccer with my friends.", "nu":"La nhɔakä ni̱ kurɛ ci̱ökä. La ɣän ɛ ŋar kɛ kurɛ ci̱ökä kɔnɛ mäthni̱ kä."},
                {"s": "Diew","side": "b","en": "I like basketball, too.", "nu":"La nhɔakä ni̱ kurɛ ɣo̱o̱thä, bä."},
                {"s": "Jal","side": "a","en": "I like volleyball, too.", "nu":"La nhɔakä ni̱ kurɛ tetdä, bä."},
                {"s": "Diew","side": "b","en": "Do you like tennis?", "nu":"Ji̱n la nhɔki̱ tɛnith?"},
                {"s": "Jal","side": "a","en": "Yes, I like tennis. What about you?", "nu":"ÄäƔ, la nhɔakä ni̱ tɛnith. kä Ji̱n?"},
                {"s": "Diew","side": "b","en": "I like soccer.", "nu":"La nhɔakä ni̱ kurɛ ci̱ökä."},
                {"s": "Jal","side": "a","en": "Do you play soccer with your friends?", "nu":"La ji̱n ɛ ŋar kɛ kurɛ ci̱ökä yiɛnɛ mäthni̱ ku?"},
                {"s": "Diew","side": "b","en": "Yes, I play soccer with my friends.", "nu":"ÄäƔ, la ɣän ɛ ŋar kɛ kurɛ ci̱ökä kɔnɛ mäthni̱ kä."}
              ]
            }
          ],
          "discussion": [],
          "patterns": [
            {"en": "I want to buy medicine at the drugstore.", "nu": "Ɣän göörä kɔk kɛ wäl gua̱a̱th wal."},
            {"en": "My father is a good tennis player.", "nu": "Gua̱a̱r ɛ ŋäär tɛnithä mi gɔaa."},
            {"en": "That girl has a cute dress and a cute bookbag.", "nu": "Nyam ɛmɔ tëë kɛ bi̱i̱ mi gɔaa kɛnɛ ro̱o̱m-buɔkni̱ mi gɔaa."},
            {"en": "I want to buy a toy at the department store.", "nu": "Ɣän göörä kɔk kɛ duŋ ŋarä kä thuk ko̱kä."},
            {"en": "My mother gave me some candy.", "nu": "Maar cɛ ɣä moc kɛ alawani̱."},
            {"en": "The baseball player lives in the USA.", "nu": "Ŋäär kurɛkä piɛny cieŋɛ kä USA."},
            {"en": "The students are in the classroom.", "nu": "Dho̱li̱ duël gɔ̱rä tekɛ duel ŋi̱i̱cä."}
          ]
        },
        {
          "number": 5,
          "title": "Camping",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Duop", "side": "a", "en": "What do you want to do this weekend?", "nu": "Ɛ ŋu go̱o̱ri̱ bi lɛl kɛ ni̱n lɔ̱ŋä ti̱ti̱?"},
                {"s": "Jany", "side": "b", "en": "I want to go to the mountains.", "nu": "Ɣän göörä wä päämni̱."},
                {"s": "Duop", "side": "a", "en": "Why do you want to go there?", "nu": "Ɛ ŋu go̱o̱ri̱ wä ɛn thɔ̱ŋɔ?"},
                {"s": "Jany", "side": "b", "en": "I want to go camping! I want to sleep outside in a tent.", "nu": "Ɣän göörä wä ja̱l dɔɔr! Ɣän göörä tɔ̱ɔ̱c raar rɛy kɛmɛkä."},
                {"s": "Duop", "side": "a", "en": "That sounds like fun! I want to go camping, too! Can I go with you?", "nu": "Ce̱t lieŋdɛ kɛ mi dëë nhɔk! Ɣän göörä wä ja̱l dɔɔr, bäni̱! Ɣän /cä dee wä kɛɛl kɛ ji̱?"},
                {"s": "Jany", "side": "b", "en": "You will have to ask your parents first.", "nu": "Bi̱ diëëth ku kɔn thiec."}
              ]
            }
          ],
          "discussion": [
            {"en": "Where do Jany and Duop want to go to?", "nu": "Ɛ wininth go̱o̱r Ja̱ny kɛnɛ Duɔ̱ɔ̱p wä thi̱n ɔ?"},
            {"en":"Do you like to go camping?","nu":"Ji̱n la nhɔki̱ ja̱l dɔaar?"},
            {"en": "What do they want to do?", "nu": "Ɛ ŋu go̱o̱r kɛn lëlɛ mɔ?"},
            {"en": "What can you see in the mountains?", "nu": "Ɛ le̱e̱ ŋu deri̱ nɛn rɛy päämni̱ mɔ?"},
            {"en": "What do you want to do this weekend?", "nu": "Ɛ ŋu go̱o̱ri̱ i̱ bi lɛl kɛ ni̱n lɔ̱ŋä ti̱ti̱?"}
          ]
        },
        {
          "number": 6,
          "title": "Saving Money",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Mom", "side": "a", "en": "What are you doing, Nyanene?", "nu": "Ɛ ŋu lɛli̱ mɔ, Nyanɛnɛ?"},
                {"s": "Nyanene", "side": "b", "en": "I'm counting my money.", "nu": "Ɣän kuɛ̈nä ni yio̱o̱w kä"},
                {"s": "Mom", "side": "a", "en": "How much do you have?", "nu": "Ti̱i̱ kɛ yio̱w da̱ŋ di̱?"},
                {"s": "Nyanene", "side": "b", "en": "I have 14 dollars. I don’t have enough to buy a new video game.", "nu": "Ɣän ta̱a̱ kɛ yio̱w da̱ŋ wäl ŋuaan. Ɣän /cä tekɛ yio̱w ti̱ ro̱ŋ ti kɔakɛ vi̱diö gëëm."},
                {"s": "Mom", "side": "a", "en": "How much do you need?", "nu": "Ji̱n go̱o̱ri̱ yio̱w da̱ŋ di̱?"},
                {"s": "Nyanene", "side": "b", "en": "I need to save 5 more dollars to buy the video game.", "nu": "Ɣän göörä ɣöö bä yio̱w da̱ŋ dhieec ti̱ kɔ̱kiɛn dol kɛ ɣöö bä kɔk kɛ video game."},
                {"s": "Mom", "side": "a", "en": "Are you sure you want to spend all of your money?", "nu": "Ɛ thuɔ̱k i̱ go̱o̱ri̱ bi̱ yio̱w ku diaal kɔak?"},
                {"s": "Nyanene", "side": "b", "en": "I think it’s fun to spend money, don’t you?", "nu": "Guiɛcä jɛ, ɛ mi̱ tɛth lɔc nath ɛn kɔk yio̱wni̱, /ciɛ guic i̱nɔ?"}
              ]
            }
          ],
          "discussion": [
            {"en": "Do you like to save money or spend money?", "nu": "Ji̱n nhɔki̱ ni̱ tɔ̱a̱w yio̱o̱wni̱ kiɛ nhɔki̱ ni̱ thuɔ̱k yio̱o̱wni̱?"},
            {"en": "What do you like to spend money on?", "nu": "Ɛ ŋu la nhɔki̱ ɣöö thuki̱ yio̱w ku thi̱n?"},
            {"en": "How much money do you have right now?", "nu": "Ji̱n ti̱i̱ kɛ yio̱w da̱ŋ di̱ ɛn tämɛ?"},
            {"en": "If you had 1,000 dollars, what would you buy?", "nu": "Mi̱ ci̱ te kɛ yio̱w ti̱ ki̱th, ɛ ŋu deri̱ kɔk ɔ?"}
          ]
        },
        {
          "number": 7,
          "title": "Playing Outside",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Dang", "side": "a", "en": "What do you want to do today, Buay?", "nu": "Ɛ ŋu go̱o̱ri̱ i̱ bi lɛl ɛn walɛ, Buay?"},
                {"s": "Buay", "side": "b", "en": "I want to play baseball with my little brother. What do you want to do?", "nu": "Ɣän göörä ŋar kɛ kurɛ piɛny kɛɛl kɛ dämaar. Ji̱n ɛ ŋu go̱o̱ri̱ i̱ bi lɛl?"},
                {"s": "Dang", "side": "a", "en": "I want to play outside, but I can’t.", "nu": "Ɣän göörä ɣöö bä ŋar raar, dundɛ ɣöö cä rɔ luäŋ?"},
                {"s": "Buay", "side": "b", "en": "Why not?", "nu": "Kɛ ɣöö i̱di̱?"},
                {"s": "Dang", "side": "a", "en": "Because there is a big brown dog outside. I am afraid the big dog will bite me.", "nu": "Kɛ ɣöö tëkɛ ji̱o̱k mi lual mi di̱i̱t mi te raar. Ɣän dualä kɛ ɣöö jio̱k mi di̱i̱t bɛ ɣä ka̱c."},
                {"s": "Buay", "side": "b", "en": "I’m not afraid of dogs! Come on, let’s go outside!", "nu": "Ɣän cä dual kɛ jio̱o̱k! Bër, can wä raar!"}
              ]
            }
          ],
          "discussion": [
            {"en": "What is Dang afraid of?", "nu": "Ɛ le̱e̱ ŋu dual Daaŋ kɛ jɛ?"},
            {"en": "What are you afraid of?", "nu": "Ɛ ŋu duali̱ kɛ jɛ?"},
            {"en": "Why are you afraid?", "nu": "Ɛ ɣöö di̱ duali̱ kɛ jɛ?"},
            {"en": "What animals can bite you?", "nu": "Kɛ ley ti kiɛn dee ji̱ kac?"}
          ]
        },
        {
          "number": 8,
          "title": "Birthday Presents",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Nyalual", "side": "a", "en": "Hi Nyarial. Where are you going?", "nu": "Nyɛriaal maalɛ. Ji̱n wi̱i̱ winith?"},
                {"s": "Nyarial", "side": "b", "en": "I’m going to the department store.", "nu": "Ɣän wa̱a̱ gua̱th ko̱kä min di̱i̱t."},
                {"s": "Nyalual", "side": "a", "en": "What are you going to do there?", "nu": "Ɛŋu wi̱i̱ lɛl ɔ ɛn wani̱?"},
                {"s": "Nyarial", "side": "b", "en": "I want to buy a nice present for my mother.", "nu": "Ɣän göörä ɣöö bä muc mi gɔaa kök maar."},
                {"s": "Nyalual", "side": "a", "en": "Why do you want to give your mother a present?", "nu": "Ji̱n go̱o̱ri̱ ɣöö moci̱ muɔɔr kɛ muc kɛ ɣöö i̱di̱?"},
                {"s": "Nyarial", "side": "b", "en": "I always give my mother a present on her birthday!", "nu": "La Ɣän maar a muɔcä muc ni ciaŋ kɛ cäŋ däpädɛ!"},
                {"s": "Nyalual", "side": "a", "en": "Today is your mother’s birthday?", "nu": "Walɛ ɛ cäŋ däpä muɔɔr?"},
                {"s": "Nyarial", "side": "b", "en": "Yes!", "nu": "Ɣää!"},
                {"s": "Nyalual", "side": "a", "en": "Tell her “Happy Birthday” for me.", "nu": "Läri̱ ɛ jɛ kɛ kui̱dä i̱ “A Tɛ̈th Lɔaac Kɛ Cäŋ Däpä wä kä ji̱.”"}
              ]
            }
          ],
          "discussion": [
            {"en": "When is your birthday?", "nu": "Cäŋ däpädu ɛ nɛy?"},
            {"en": "What presents do you want for your birthday?", "nu": "Kɛ muc ti kiɛn la go̱o̱ri̱ kɛ cäŋ däpädu?"},
            {"en": "Do you like to buy presents for other people?", "nu": "Ji̱n nhɔki̱ ɣöö kɔki̱ muc kɛ kui̱ nɛɛni̱ kɔ̱kiɛn?"}
          ],
          "patterns": [
            {"en": "I go to school everyday.", "nu": "La wa̱a̱ duel gɔ̱rä ni̱ ciaŋ."},
            {"en": "He eats pizza in the restaurant.", "nu": "Mi̱thɛ kɛ pidha luaak kua̱n."},
            {"en": "They play baseball on Friday.", "nu": "La ŋarkɛ kɛ kurɛ piɛny kɛ dhieeclätni̱."},
            {"en": "He hits me!", "nu": "Pi̱mɛ ɣä!"},
            {"en": "You read book very fast.", "nu": "La kuɛɛni̱ buɔkni̱ kɛ pɛ̈th."},
            {"en": "My dog eats a lot of food.", "nu": "Jio̱k dä la camɛ kuan ti̱ ŋuan."}
          ]
        }
      ]
    },
    {
      "number": 2,
      "title": "Trips & Friends",
      "local_title": "Jäl Kɛnɛ Mäthni̱",
      "lessons": [
        {
          "number": 9,
          "title": "Museum Trip",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Bil", "side": "a", "en": "What are you doing this weekend?", "nu": "Ɛŋu mi bi lɛl kɛ ni̱n lɔ̱ŋä ɛ ti̱?"},
                {"s": "Jack", "side": "b", "en": "I want to go to the museum.", "nu": "Ɣän göörä wä gua̱a̱th kuakni̱ tëë wal"},
                {"s": "Bil", "side": "a", "en": "Why do you want to go there?", "nu": "Ɛŋu mɔ go̱o̱ri̱ ɣöö bi̱ wä ɛn thɔ̱ŋi̱?"},
                {"s": "Jack", "side": "b", "en": "I want to look at the old paintings!", "nu": "Ɣän göörä ɣöö bä guic kɛ bili ŋɔaani ëë wal."},
                {"s": "Bil", "side": "a", "en": "When do you want to go?", "nu": "Ji̱n go̱o̱ri̱ wä i̱ nɛy?"},
                {"s": "Jack", "side": "b", "en": "I want to go tomorrow or the day after tomorrow.", "nu": "Ɣän göörä wä i̱ruun kiɛ i̱muɔlä."},
                {"s": "Bil", "side": "a", "en": "Can I go with you?", "nu": "Ɣän dëë wä kɛɛl kɛ ji̱?"},
                {"s": "Jack", "side": "b", "en": "You should ask your friend first.", "nu": "Ji̱n bi diëëth ku kɔn thiec."}
              ]
            }
          ],
          "discussion": [
            {"en": "Is there a museum where you live?", "nu": "Tëëkɛ gua̱th kuakni̱ tëë wal guäth in cieŋi̱ thi̱n?"},
            {"en": "What can you see in a museum?", "nu": "Ɛŋu deri̱ nɛn gua̱a̱th kuakni̱ tëë wal."},
            {"en": "What will you do this weekend?", "nu": "Ɛŋu mi bi lɛl kɛ ni̱n lɔ̱ŋä ti̱ti̱?"},
            {"en": "What will you do the day after tomorrow?", "nu": "Ɛŋu mi bi lɛl i̱muɔlä"}
          ]
        },
        {
          "number": 10,
          "title": "Gambella Trip",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Nyapanom", "side": "a", "en": "Hi, Nyakaka! Long time no see!", "nu": "Maalɛ, Nyakakä! Ci kɔn jäny ken kɔn met jëk!"},
                {"s": "Nyakaka", "side": "b", "en": "Hi, Nyapanom! How are you?", "nu": "Maalɛ, Nyɛpanɔm! Wi̱i̱ i̱di̱?"},
                {"s": "Nyapanom", "side": "a", "en": "I\u2019m fine. Where were you last week?", "nu": "Wa̱a̱ ɛ gɔaa. Ji̱n ti̱i̱ ni̱kä kɛ juɔk ëë ci̱ wä?"},
                {"s": "Nyakaka", "side": "b", "en": "I went to Gambella with my mother.", "nu": "Ɣän cä wä kä Gämbɛl kɛɛl kɛ maar."},
                {"s": "Nyapanom", "side": "a", "en": "Wow! I want to go to Gambella.", "nu": "Ɣaywaa! Ɣän göörä wä kä Gämbɛl."},
                {"s": "Nyakaka", "side": "b", "en": "What did you do there?", "nu": "Ɛŋu mi cu yiɛn ɛ la̱t ɛn wani̱?"},
                {"s": "Nyapanom", "side": "a", "en": "We played and went shopping. We also went to museum and an amusement park. I like Gambella. Everything is clean and neat.", "nu": "Cu nɛy ŋar kä cu nɛy wä kɔk. Kɔn bä cu nɛy wä guäth kuakni̱ tëë wal kɛnɛ gua̱th kuëri̱. Ɣän nhɔakä Gämbɛl. Ŋɔak diaal gɔwkɛ kä puɔthkɛ."},
                {"s": "Nyakaka", "side": "b", "en": "I hope I can go someday.", "nu": "Ɣän guiɛcä jɛ dee ɣän lɛ wä cäŋkɛl."}
              ]
            }
          ],
          "discussion": [
            {"en": "What did you do yesterday?", "nu": "Ci̱ ŋu la̱t pan?"},
            {"en": "What countries do want to go to?", "nu": "Kɛ wi̱i̱ tin kiɛn go̱o̱ri̱ wä thi̱n ɔ?"},
            {"en": "What is your favourite place?", "nu": "Ɛ gua̱th ith nhɔki̱ ɛlɔ̱ŋ?"}
          ]
        },
        {
          "number": 11,
          "title": "Older Brother and Younger Brother",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Tut", "side": "a", "en": "Are you busy today, Chuol?", "nu": "Cuɔɔl! Ril ji̱n ɛn walɛ?"},
                {"s": "Chuol", "side": "b", "en": "I am a little busy. I am doing my homework, but I will finish in 10 minutes. Do you want to play with me?", "nu": "Ril ɣän kä tɔt. Ɣän ta̱a̱ lät kɛ la̱tciëŋ dä, dundɛ ɣöö bä jɛ thuk rɛy kuɛ̈nni̱ thakä da̱ŋ wäl. Go̱o̱r ji̱n ŋar kɛ ɣä kɛɛl?"},
                {"s": "Tut", "side": "a", "en": "Yeah, let\u2019s go ride our bicycles.", "nu": "Ɣɔ̱ɔ̱n, Ɛ kɔn wä gɛɛr kɛ jio̱k thilikni̱ kɔn"},
                {"s": "Chuol", "side": "b", "en": "Ok. Where do you want to go?", "nu": "Ɣɔ̱ɔ̱. Kä go̱o̱r ji̱n wä ni̱kä?"},
                {"s": "Tut", "side": "a", "en": "Let\u2019s go to the petting zoo!", "nu": "Ɛ kɔn wä gua̱th leyni̱ ciëŋ."},
                {"s": "Chuol", "side": "b", "en": "I am sorry, Tut. I don\u2019t want to go to the petting zoo. I went there yesterday. Let\u2019s go to the university!", "nu": "Päli̱ ɣä i̱kä, Tuut. /Ci̱ ɣän go̱r kɛ wä gua̱a̱th leyni̱ ciëŋ. Ɣän cä wä thi̱n pan. Ɛ kɔn wä duël gɔ̱rä min di̱i̱t!"},
                {"s": "Tut", "side": "a", "en": "Okay! Maybe we will see older brother. He\u2019s a student there.", "nu": "Ɣɔ̱ɔ̱ gɔaa! Dɔ̱ŋ bi̱ kɔn dämaar in di̱i̱t wä jek."}
              ]
            }
          ],
          "discussion": [
            {"en": "Do you have any older brothers? Older sisters? Younger brothers? Younger sisters?", "nu": "Ji̱n ti̱i̱ kɛ dämuɔɔri̱ ti̱ di̱t? Nyi̱muɔɔri̱? Dämuɔɔri̱ ti̱ tɔatni̱? Nyi̱muɔɔri̱ ti tiɛtni̱?"},
            {"en": "What do you do after you finish your homework?", "nu": "Ɛ ŋu la ji̱n a lät kɛ kɔr kä mi̱ ci̱ thuɔ̱k kɛ la̱t kɛ la̱tciëŋ?"},
            {"en": "What days are you busy? What days are you free?", "nu": "Kɛ ni̱n ti kiɛn ril kɛ ji̱? Kɛ ni̱n ti kiɛn lɔr kɛ ji̱?"},
            {"en": "What can you see at the university?", "nu": "Ɛ ŋu dee ji̱n ɛ nɛn duel gɔ̱rä in di̱i̱t?"}
          ]
        },
        {
          "number": 12,
          "title": "Meeting a Foreigner",
          "dialogues": [
            {
              "title": "Dialogue 1: Meeting a Foreigner",
              "exchanges": [
                {"s": "Nyachudier", "side": "a", "en": "Look, Dad! There is a foreigner over there.", "nu": "Nɛnɛ, Guä! Tëë juɔ̱r mi̱a̱ thɔ̱ŋ ɛmi̱."},
                {"s": "Dad", "side": "b", "en": "I see him, Nyachudier. Go ask him some questions.", "nu": "Nɛn ɣän jɛ, Nyacudiɛɛr. Wër thiec jɛ kɛ thieecni̱."},
                {"s": "Nyachudier", "side": "a", "en": "No, I am too shy.", "nu": "Ɣëy, ɣän pöcä ɛlɔ̱ŋ."},
                {"s": "Dad", "side": "b", "en": "Don\u2019t be afraid. We should practice our English.", "nu": "/Cu dual. Dee kɔn Thok Kawayni̱ dan a com."},
                {"s": "Nyachudier", "side": "a", "en": "Ok. What should I ask him?", "nu": "Gɔaaɛ. Ɛŋu dee ɣän ɛ thieec jɛ?"},
                {"s": "Dad", "side": "b", "en": "Ask him what his name is and where is from. Ask him how old he is and what job he does.", "nu": "Thiec jɛ i̱ cɔal ciöt dɛ i̱di̱ kɛnɛ gua̱a̱th in bëë thi̱n. Thiec jɛ i̱ jɛn tëë run da̱ŋ di̱ kɛnɛ ɣöö ɛ la̱t ŋu min lätdɛ."},
                {"s": "Nyachudier", "side": "a", "en": "Ok\u2026", "nu": "Gɔaaɛ..."}
              ]
            },
            {
              "title": "<br></br>Dialogue 2: Meeting the Foreigner",
              "exchanges": [
                {"s": "Nyachudier", "side": "a", "en": "Hello mister.", "nu": "Maalɛ wutɛ."},
                {"s": "Douglas", "side": "b", "en": "Hello.", "nu": "Maalɛ."},
                {"s": "Nyachudier", "side": "a", "en": "What is your name?", "nu": "Cɔal kɛ ciötdu i̱di̱?"},
                {"s": "Douglas", "side": "b", "en": "My name is Douglas. What is your name?", "nu": "Ciötdä ɛ Douglath. Cɔal kɛ ciötdu i̱di̱?"},
                {"s": "Nyachudier", "side": "a", "en": "My name is Nyachudier. Where are you from?", "nu": "Ciötdä ɛ Nyacudier. Bä ji̱n ni̱kä?"},
                {"s": "Douglas", "side": "b", "en": "I am from Chicago.", "nu": "Bä ɣän kä Ci-ka-gö."},
                {"s": "Nyachudier", "side": "a", "en": "Where is Chicago?", "nu": "Ci-ka-gö tëë ni̱kä?"},
                {"s": "Douglas", "side": "b", "en": "Chicago is in the USA.", "nu": "Ci-ka-gö tëë kä Mɛrkɛm."},
                {"s": "Nyachudier", "side": "a", "en": "Oh. What job do you do?", "nu": "ÖƔ. La lätdi̱ ni̱ la̱t ŋu?"},
                {"s": "Douglas", "side": "b", "en": "I am an English Teacher.", "nu": "Ɛ ɣän Ŋi̱i̱c Thuɔk Kawaay."},
                {"s": "Nyachudier", "side": "a", "en": "It\u2019s nice to meet you!", "nu": "Ci̱ lɔcdä tɛɛth kɛ ɣöö cä jëk kɛ ji̱!"},
                {"s": "Douglas", "side": "b", "en": "Nice to meet you, too!", "nu": "Ci̱ lɔcdä tɛɛth kɛ ɣöö cä jëk kɛ ji̱, bä!"}
              ]
            },
            {
              "title": "Dialogue 3: Talking to Dad about the Foreigner",
              "exchanges": [
                {"s": "Dad", "side": "a", "en": "Did you ask him questions?", "nu": "Ji̱n ci̱ jɛ thiec kɛ thiecni̱?"},
                {"s": "Nyachudier", "side": "b", "en": "Yes, I did. His name is Douglas and he is from Chicago.", "nu": "Ɣää, cɛ jɛ thiec. Ciötdɛ ɛ Douglath kä jɛn bëë kä Ci-ka-gö."},
                {"s": "Dad", "side": "a", "en": "Where is Chicago?", "nu": "Ci-ka-gö tëë ni̱kä?"},
                {"s": "Nyachudier", "side": "b", "en": "Chicago is from USA. He is an English teacher.", "nu": "Ci-ka-gö tëë kä Mɛrkɛm. Jɛn ɛ ŋi̱i̱c Thuɔk Kawaay."},
                {"s": "Dad", "side": "a", "en": "How old is he?", "nu": "Jɛn tëë run di̱?"},
                {"s": "Nyachudier", "side": "b", "en": "I forgot to ask him.", "nu": "Ci̱ wi̱c dä ruëëc kɛ ɣöö dëë jɛ thiec."}
              ]
            }
          ]
        },
        {
          "number": 13,
          "title": "Borrowing a Pencil",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Nyak", "side": "a", "en": "I forgot to bring my pencil box. Can I borrow a pencil, Nyayop?", "nu": "Cä jɛ pa̱l ruëëc ɛn ɣöö no̱ŋ ɣän thanduk galamni jiath dä. /Ci̱ ɣän galam jiath dee ka̱n, Nyayop?"},
                {"s": "Nyayop", "side": "b", "en": "I am sorry, Nyak. I don\u2019t lend my pencils. I will sell you a pencil for 10 dollars.", "nu": "Päli̱ ɣä i̱kä, Nya̱a̱k. /Cä galamni̱ kä a gua̱a̱lä. Bi̱ ɣän galam jiaath kɔak kä ji̱ kɛ yio̱w da̱ŋ wäl."},
                {"s": "Nyak", "side": "a", "en": "I don\u2019t have 10 dollars.", "nu": "Thiɛlɛ ɣä yiöw da̱ŋ wäl."},
                {"s": "Nyayop", "side": "b", "en": "Sorry. Next time don\u2019t forget your pencil box.", "nu": "Rutdɛ. Kɛ cäŋ mi dɔ̱ŋ cu ro̱o̱m galamni̱ du päl ruëëc."},
                {"s": "Nyak", "side": "a", "en": "You don\u2019t have to be so selfish!", "nu": "/Cu rɔ jak kä bi a reel!"}
              ]
            }
          ],
          "discussion": [
            {"en": "What do you lend to your friends?", "nu": "Ɛŋu mi la ji̱n a käm mäthni̱ ku?"},
            {"en": "What should you do if you forget your pencil?", "nu": "Ɛŋu mi deri̱ lɛl mi ci̱ ji̱n galam jiaathdu pa̱l bath?"},
            {"en": "Are you a selfish, or do you share?", "nu": "Ɛ ji̱n reel, kiɛ la ji̱n ɛ muc?"}
          ]
        },
        {
          "number": 14,
          "title": "Asking for Help",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Gatwech", "side": "a", "en": "Let\u2019s ride our bicycles to the park.", "nu": "Ɛ kɔn jio̱k thilikni̱ kɔn gɛr wi̱i̱ kuëër."},
                {"s": "Gatuor", "side": "b", "en": "I don\u2019t think I can go. My mother said that a storm is coming today. We should stay home.", "nu": "/Ci̱ ɣän ɛ guic i bä wä. Maar cɛ wä thul bëëkɛ ɛn walɛ. Gɔaa ɣöö dënɛ te cieŋ."},
                {"s": "Gatwech", "side": "a", "en": "Oh, come on, Are you afraid of the rain.", "nu": "Öɣ, A ben ni̱ ji̱n, dual ji̱n kɛ nhiaal."},
                {"s": "Gatuor", "side": "b", "en": "I\u2019m not afraid of the rain, but I\u2019m afraid of the lightning.", "nu": "/Ci̱ ɣän dual kɛ nhial, kuɛ la ɣöö dual ɣän kɛ ma̱a̱r nhial."},
                {"s": "Gatwech", "side": "a", "en": "Oh. I forgot about the lightning. You\u2019re probably right. We should stay home.", "nu": "Ööw, Ci̱ wi̱c dä ruëëc kɛ ma̱a̱r nhial. Ji̱n ti̱i̱ ni̱ cuɔ̱ɔ̱ŋ. Gɔaa ɣöö dënɛ te cieŋ."}
              ]
            }
          ],
          "discussion": [
            {"en": "What can you see and hear during a storm?", "nu": "Ɛŋu mi̱ deri̱ nɛn kä deri̱ liŋ kɛ gua̱a̱th in put thul."},
            {"en": "What are you afraid of? Are you afraid of lightning?", "nu": "Ɛŋu dual kɛ ji̱? Dual ji̱n kɛ ma̱a̱r nhial?"},
            {"en": "Why do you think rain is good? Why do you think rain is bad?", "nu": "Ɛŋu gui̱ci̱ ɣöö nhial gɔaaɛ ɔ? Ɛŋu gui̱ci̱ ɣöö nhial jiäkɛ ɔ?"},
            {"en": "What do you like to do when there is a storm?", "nu": "Ɛŋu la nhɔk ji̱n lätni̱ dɛ mi̱ ci̱ ɣɔw te kɛ nhiaal."}
          ],
          "patterns": [
            {"en": "The boy buys flowers to give to his mother.", "nu": "Ɛn dho̱o̱l kɔkɛ gaakni̱ ti̱ tho̱pɛ man."},
            {"en": "The student has a girlfriend.", "nu": "Ɛn gat duël gɔ̱rä tëë kɛ luum."},
            {"en": "I forget to bring my pencil.", "nu": "La wi̱c dä a ruec kɛ no̱o̱ŋ galamä dä."},
            {"en": "I will sell you a pencil for 10 dollars.", "nu": "Ɣän bä galam kɔak kä ji̱ kɛ yio̱w da̱ŋ wäl."},
            {"en": "The girls practice English with the foreigner.", "nu": "Kɛn guaar cuɔmkɛ Thok Kawaay kɛɛl kɛ ram mi̱ juɔ̱r."},
            {"en": "The man lives in USA, but the woman lives Uganda.", "nu": "Ɛn wut cieŋɛ kä Mɛrkɛm kuɛ la ɣöö ciek cieŋɛ kä Yuganda."},
            {"en": "There is a storm, so I don\u2019t want to play outside.", "nu": "Te ɣɔw kɛ thul, /cä go̱r kɛ ŋar raar."}
          ]
        },
        {
          "number": 15,
          "title": "Valentine\u2019s Day",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Buay", "side": "a", "en": "What are you doing, Wal?", "nu": "Ɛŋu lɛli̱ mɔ, Wäl?"},
                {"s": "Wal", "side": "b", "en": "I am buying a flowers to give my mother.", "nu": "Ɣän kökä kɛ gaakni ti ka̱mä maar."},
                {"s": "Buay", "side": "a", "en": "Why are you buying flowers for your mother?", "nu": "Ɛŋu ko̱k ji̱n muɔɔr ikä kɛ gaakni̱ kɛ jɛ ɔ?"},
                {"s": "Wal", "side": "b", "en": "Because today is Valentine\u2019s day.", "nu": "Ɛ ɣöö ɛn walɛ ɛ Cäŋ Nho̱kä."},
                {"s": "Buay", "side": "a", "en": "Oh, I forget! I should buy some flower for my girlfriend.", "nu": "Ööw, Cä jɛ pa̱l ruëc! dëë luumdä ko̱k i̱kä kɛ gaakni."},
                {"s": "Wal", "side": "b", "en": "Do you have a girlfriend?", "nu": "Ji̱n ti̱i̱ kɛ luum?"},
                {"s": "Buay", "side": "a", "en": "Yes, but don\u2019t tell anybody!", "nu": "Ɣää, kuɛ la ɣöö cu jɛ lär ran!"}
              ]
            }
          ],
          "discussion": [
            {"en": "Do you know anybody who has a boyfriend or girlfriend?", "nu": "Tëë kɛ ram mi ŋäci̱ mi te kɛ go̱o̱r kiɛ luum?"},
            {"en": "What is a good gift for Valentine\u2019s Day?", "nu": "Ɛ min diɛn la muc mi gɔaa kɛ kui̱ Ca̱ŋ Nho̱kä?"},
            {"en": "Why do girls like flowers?", "nu": "Ɛŋu mɔ la nhɔk nyier gaakni̱ ɔ?"}
          ],
          "patterns": [
            {"en": "He buys flowers for his girlfriend.", "nu": "Jɛn ko̱kɛ gaakni luumdɛ."},
            {"en": "The dog runs with the cat.", "nu": "Ɛn ji̱o̱k riŋɛ kɛɛl kɛ nyaaw."},
            {"en": "I practice baseball after school.", "nu": "La cuɔmä rɔ kɛ ŋar kurɛkä piɛny kɛ kɔr duëël gɔ̱rä."},
            {"en": "I have a birthday present for my mother.", "nu": "Ta̱a̱ kɛ muc ca̱ŋdäpä kɛ kui̱ maar."},
            {"en": "Can I borrow a pencil?", "nu": "Ɣän dëë galam jiaath ka̱n?"},
            {"en": "I hope I can go to Gambella.", "nu": "Ɣän guiecä jɛ dëë wä kä Gambella."},
            {"en": "Duol likes to save money, but his sister likes to spend money.", "nu": "Duɔl nhɔkɛ tɔ̱a̱w yio̱o̱ni̱, kuɛ la ɣöö nyiman nhɔkɛ riëw yio̱o̱ni̱."}
          ]
        },
        {
          "number": 16,
          "title": "Bookstore Trip",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Buay", "side": "a", "en": "Hey Bol, do you want to go to the bookstore with me?", "nu": "Ɣëy Bol, Go̱ri̱ wä gua̱th ko̱kä buɔkni̱ kɛɛl kɛ ɣä?"},
                {"s": "Bol", "side": "b", "en": "Okay. My mother gave me five dollars. I can buy a comic book.", "nu": "Ɣɔ̱ɔ̱. Maar cɛ ɣä moc kɛ yio̱w da̱ŋ dhieec. Ɣän dëë bok ca̱a̱pni wä kɔk."},
                {"s": "Buay", "side": "a", "en": "I don\u2019t like to read comic books. I like to read history books.", "nu": "Ɣän cä bok dɔaali̱ a nhɔakä. Ɣän la nhɔakä ni kuën buɔkni di̱kturi̱ ruacni."},
                {"s": "Bol", "side": "b", "en": "I think history books are boring, but comic books are fun.", "nu": "Ɣän guicä jɛ i̱ buɔkni di̱kturi̱ ruacni̱ kɛ ti̱ ŋɔ̱ɔ̱ŋ lɔc nath, dundɛ ɣöö buɔkni̱ dɔali kɛ ti̱ tɛth lɔc nath."},
                {"s": "Buay", "side": "a", "en": "Everyone is different.", "nu": "Naath diaal kɛ gööl."}
              ]
            }
          ],
          "discussion": [
            {"en": "Where do Bol and Buay want to go?", "nu": "Ɛ winith go̱o̱r Bol kɛnɛ Buay wä thi̱n?"},
            {"en": "What kind of books does Buay like to read?", "nu": "Kɛ buɔkni tin kiɛn nhɔk Buay ni kuën diɛn ɔ?"},
            {"en": "What kind of books do you like to read?", "nu": "Kɛ buɔkni tin tith nhɔki̱ kuën diɛn ɔ?"},
            {"en": "What do you think is boring?", "nu": "Ɛ ŋu guici̱ i̱ ɛ mi̱ ŋɔ̱ɔ̱ŋ lɔc nath?"},
            {"en": "What do you think is fun?", "nu": "Ɛ ŋu guici̱ i̱ ɛ mi̱ tɛth lɔc nath"}
          ],
          "patterns": [
            {"en": "The dog bites the boy.", "nu": "Jio̱k kacɛ dho̱o̱l."},
            {"en": "I need more money.", "nu": "Ɣän go̱o̱rä yio̱w kɔ̱kiɛn."},
            {"en": "The bathroom is too dirty.", "nu": "Duel puɔkä ɛ mi̱ jiääk ɛlɔ̱ŋ."},
            {"en": "Bille borrows a pencil everyday.", "nu": "Bilɛ la limɛ kɛ galam jiath ni ciaŋ."},
            {"en": "Tennis is my favorite sport.", "nu": "Tɛnnith ɛ ŋarä min cɛ tuɔm lɔcdä."},
            {"en": "The foreigner practices English every afternoon.", "nu": "Ram mi röl comɛ rɔ kɛ Thok Nath kɛ bua̱k ca̱ŋ."},
            {"en": "Everyone is different.", "nu": "Naath diaal kɛ gööl."},
            {"en": "Jock and Nyajany ride their bicycles on the weekend.", "nu": "Jɔk kɛnɛ Nyɛja̱ny gɛ̈rkɛ jio̱k thilikni kiɛn kɛ ni̱n lɔ̱ŋä."},
            {"en": "The teacher lends pencils to the students.", "nu": "Ŋi̱i̱c tho̱pɛ galamni̱ gaat duël gɔ̱rä."}
          ]
        }
      ]
    },
    {
      "number": 3,
      "title": "Weekend Adventures",
      "local_title": "Jäl Tɛthälɔac Kɛ Ni̱n Lɔ̱ŋä",
      "lessons": [
        {
          "number": 17,
          "title": "Traveling to the USA",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Koang", "side": "a", "en": "When are you going to go to the USA, Chuol?", "nu": "Bi̱ yiɛn wä kä USA i̱ nɛy, Cuɔɔl?"},
                {"s": "Chuol", "side": "b", "en": "We are going to go to the USA on Friday.", "nu": "Bi̱ nɛy wä kä USA kɛ dhieeclätni̱."},
                {"s": "Koang", "side": "a", "en": "What will you do in the USA?", "nu": "Ɛ ŋu bi̱ yiɛn ɛ wä la̱t kä USA mɔ?"},
                {"s": "Chuol", "side": "b", "en": "We will visit my family and drive to the mountains. And maybe we will drive to Mexico.", "nu": "Bi̱ nɛy ciëë-maari̱ wä gui̱l kä bi̱ nɛy wä päämni̱. Kä dɔ̱ŋ bi̱ nɛy wä kä Mɛkthikö."},
                {"s": "Koang", "side": "a", "en": "Why do you want to go to Mexico?", "nu": "Ɛ ŋu go̱o̱r yiɛn wä kä Mɛk-thi-kö mɔ?"},
                {"s": "Chuol", "side": "b", "en": "We want to go shopping in Mexico.", "nu": "Go̱o̱r nɛy wä ko̱kä kä Mɛk-thi-kö."},
                {"s": "Koang", "side": "a", "en": "When are you going to come back to Taiwan?", "nu": "Bi̱ yiɛn luny jɔk i̱ nɛy?"},
                {"s": "Chuol", "side": "b", "en": "We will come back to South Sudan in two weeks.", "nu": "Bi̱ nɛy luny kä Jinub Thudan rɛy juɔkni̱ da̱ŋ rɛw."}
              ]
            }
          ],
          "discussion": [
            {"en": "Look at the map", "nu": "Guic thurɛ wi̱i̱ni̱"},
            {"en": "Find the countries: Mexico, Taiwan, USA", "nu": "Go̱o̱rni̱ röl: Mexico, Taiwan, USA"},
            {"en": "What countries do you want to visit?", "nu": "Kɛ röl ti kiɛn go̱o̱ri̱ tɔ̱ i̱ bi gui̱l?"},
            {"en": "What will Chuol do in the USA?", "nu": "Ɛ ŋu bi Cuɔɔl ɛ lɛl ɔ kä USA?"},
            {"en": "Why does Chuol want to go to Mexico?", "nu": "Ɛ ɣöö di̱ go̱o̱r Cuɔɔl wä kä Mɛ-thi-kö kɛ jɛ?"},
            {"en": "What will you do this weekend?", "nu": "Bi̱ yiɛn ŋu lɛl kɛ ni̱n lɔ̱ŋä ɛ ti̱?"}
          ],
          "patterns": [
            {"en": "The bookstore is very far from here.", "nu": "Luak Buɔkni ɛ mi na̱n ɛlɔ̱ŋ kɛ wanɛmɛ."},
            {"en": "Taiwan is a small country.", "nu": "Taywan ɛ ro̱l mi̱ tɔt."},
            {"en": "My family likes to play outside.", "nu": "Ciëŋ maari̱ nhɔakɛ ŋar raar."},
            {"en": "The pizza looks delicious!", "nu": "Ɛn pidha jɔcɛ com ɛ com!"},
            {"en": "Comic books are fun to read.", "nu": "Buɔkni dɔaali̱ kɛ ti tɛth lɔc nath kɛ kuën."}
          ]
        },
        {
          "number": 18,
          "title": "Swimming",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Ma\u0300y", "side": "a", "en": "Where are you going with that towel, Jɔk?", "nu": "Ji̱n wi̱i̱ ni̱kä kɛ bi̱i̱ puɔkä ɛmɔ, Jɔk?"},
                {"s": "Jɔk", "side": "b", "en": "I\u2019m going to the swimming pool. I always go swimming on Saturdays.", "nu": "Ɣän wa̱a̱ puul kët. Ɣän la këtä ni ciaŋ kɛ bäkɛllätni̱."},
                {"s": "Ma\u0300y", "side": "a", "en": "Can I go swimming with you?", "nu": "Ɣän dëë wä kɛt kɛɛl kɛ ji̱?"},
                {"s": "Jɔk", "side": "b", "en": "Is it okay with your mother?", "nu": "Ɛ mi̱ gɔaa kä muɔɔr?"},
                {"s": "Ma\u0300y", "side": "a", "en": "Yes. I\u2019m sure it\u2019s okay. I got an A on my math test, so she told me I can play this afternoon.", "nu": "Ɣää. Ɣän ŋa̱cä jɛ ɛ ɣöö ɛn mi̱ gɔaa. Cä thëm kuɛ̈ɛ̈ni̱dä la̱t agɔaa, kä maar cɛ ɣä cu jiök i̱ bä ŋar kɛ thiaŋ ɛmɛ."},
                {"s": "Jɔk", "side": "b", "en": "Okay, get your swimsuit and towel, and let\u2019s go!", "nu": "Gɔaaɛ, käni bi̱i̱ kët du kɛnɛ bi̱i̱ puɔkä du, kä can wä!"}
              ]
            }
          ],
          "discussion": [
            {"en": "Can you swim?", "nu": "Ji̱n deri̱ kɛt?"},
            {"en": "Where can you go swimming? When?", "nu": "Ji̱n deri̱ wä kɛt winith? i̱ nɛy?"},
            {"en": "What do you do in the afternoon?", "nu": "Ɛ ŋu la läti kɛ thiaŋ?"},
            {"en": "When do you use a towel?", "nu": "Ɛ gua̱a̱th indiɛn la lätdi̱ kɛ bi̱i̱ puɔkä ɔ?"}
          ],
          "patterns": [
            {"en": "I am going to the swimming pool.", "nu": "Ɣän wa̱a̱ puul kët."},
            {"en": "My mother told me that I could play this afternoon.", "nu": "Maar cɛ ɣä jiök i̱ bä ŋar kɛ thiaŋ ɛmɛ."},
            {"en": "My swimsuit and towel are in my bedroom.", "nu": "Bi̱i̱-kët dä kɛnɛ bi̱i̱-puɔkä dä tekɛ rɛy duëël tɔ̱ɔ̱cä dä."},
            {"en": "My cat is sick, so it doesn\u2019t want to eat food.", "nu": "Nyaaw dä tëë jue̱y, kä kɛ kui̱ ɛmɔ cɛ ca̱m kua̱n go̱r."},
            {"en": "She likes to listen to music.", "nu": "Jɛn nhɔkɛ ɣöö bɛ tuar liŋ."},
            {"en": "David finishes his homework every day.", "nu": "Dee-bid thukɛ la̱tciëŋdɛ ni̱ ciaŋ."},
            {"en": "Nyagoa can swim, but she said the water is too cold.", "nu": "Nyagɔa derɛ kɛt, dundɛ ɣöö cɛ wee i̱ pi̱w kɔ̱ckɛ ɛlɔ̱ŋ."},
            {"en": "My little brother thinks comic books are interesting.", "nu": "Dämaar in tɔt guicɛ jɛ i̱ buɔkni̱ dɔaali̱ gɔwkɛ."},
            {"en": "I hope I can go to Mexico someday.", "nu": "Ɣän guiɛcä jɛ bä rɔ luäŋ kɛ wä Mɛk-thi-kö cäŋkɛl."},
            {"en": "Can you lend me your pencil, please?", "nu": "Ji̱n deri̱ ɣä ka̱m kɛ galam jiaath du, ää?"}
          ]
        },
        {
          "number": 19,
          "title": "Flying Kites at the Beach",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Puoch", "side": "a", "en": "What are you doing this afternoon?", "nu": "Ɛ ŋu wi̱i̱ lɛl ɔ kɛ thiaŋ ɛmɛ?"},
                {"s": "Gai", "side": "b", "en": "I plan to go to the beach.", "nu": "Ɣän carä wä rɛy litdä."},
                {"s": "Puoch", "side": "a", "en": "Are you going to play in the sand and make sand castles?", "nu": "Wi̱i̱ ŋar rɛy litdä kä bi duël litdä wä la̱t?"},
                {"s": "Gai", "side": "b", "en": "I want to fly my new kite, so I probably won\u2019t have time to play in the sand.", "nu": "Ɣän göörä ɣöö bä käätdä min pen raar jak kä pär kɛ nhial, kä kɛ kui̱c ɛmɔ dɔ̱ŋ bä thiɛl gua̱a̱th kɛ ŋar rɛy litdä."},
                {"s": "Puoch", "side": "a", "en": "I have a kite, too! It\u2019s not new, but it has 2 strings, and it\u2019s very fast!", "nu": "Ɣän ta̱a̱ kɛ käät bä! /Ciɛ mi pen raar, dundɛ ɣöö tëkɛ kɛ dep da̱ŋ rɛw, kä pɛ̈thɛ ɛlɔ̱ŋ!"},
                {"s": "Gai", "side": "b", "en": "Do you want to come with me?", "nu": "Ji̱n go̱o̱ri̱ ɣöö bi̱ ben kɛɛl kɛ ɣä?"},
                {"s": "Puoch", "side": "a", "en": "Sure! Let\u2019s go!", "nu": "Ɣɔ̱ɔ̱n! Canɛ wä!"}
              ]
            }
          ],
          "discussion": [
            {"en": "What do you plan to do tomorrow?", "nu": "Ɛ ŋu go̱o̱ri̱ i̱ bi lɛl i̱ruun?"},
            {"en": "What can you see and do at the beach?", "nu": "Ɛ ŋu mi deri̱ nɛn kä deri̱ lɛl rɛy litdä?"},
            {"en": "Where can you fly kites?", "nu": "Ɛ winith deri̱ ka̱t jakä jäl kɛ nhial thi̱n ɔ?"}
          ]
        },
        {
          "number": 20,
          "title": "Buying Batteries",
          "dialogues": [
            {
              "exchanges": [
                {"s": "Dad", "side": "a", "en": "Are you going somewhere?", "nu": "Te ji̱n kɛ gua̱a̱th mi̱ wi̱i̱ thi̱n?"},
                {"s": "Nyepay", "side": "b", "en": "I\u2019m on my way to the convenience store to buy some batteries for my TV remote control.", "nu": "Ɣän wa̱a̱ kä thuk ko̱kä kɛ ɣöö bä dɛy kɔk kɛ kui̱ geerä TV-kä dä."},
                {"s": "Dad", "side": "a", "en": "Can you do me a favor? Can you buy some instant noodles for me?", "nu": "Ji̱n deri̱ ɣä luäk? Ji̱n deri̱ nudäl kök ɣä?"},
                {"s": "Nyepay", "side": "b", "en": "Sure. But I don\u2019t have enough money.", "nu": "Ɣɔ̱ɔ̱n. Duundɛ ɣöö ɣän cä tekɛ yio̱w ti̱ ro̱ŋ."},
                {"s": "Dad", "side": "a", "en": "Here\u2019s the five dollars.", "nu": "Nɛmɛ kɛ yio̱w da̱ŋ dhieec."},
                {"s": "Nyepay", "side": "b", "en": "Okay. I\u2019ll be right back.", "nu": "Ɣɔ̱ɔ̱. Ɣän bä luny jɔk kɛ pɛ̈th."}
              ]
            }
          ],
          "discussion" :[
            {"en":"What things have a remote control?", "nu":"Kɛ ŋɔaani ti̱ kiɛn tin tekɛ geer?"},
            {"en":"What can you buy in a convience store?", "nu":"Ɛ ŋu mi deri̱ kɔk kä thuk ko̱kä?"},
            {"en":"What favors can you do for your friends and family?", "nu":"Ɛ luäk ŋu deri̱ la̱t kɛ kui̱ määthni̱ku kɛnɛ ji̱ ciëëŋdu?"}
          ]
        },
        {
          "number":21,
          "title": "I am bored!",
          "dialogues":[
            {
              "exchanges":[
                {"s": "Nyagogo", "side":"a", "en": "I am bored. Let\u2019s do something fun!", "nu":"Lɔcdä cɛ ŋɔ̱a̱a̱ŋ. Can duɔ̱ɔ̱r mi̱ tɛth lɔaac nath la̱t!"},
                {"s": "Nyakuoth", "side":"b", "en": "Okay. Let\u2019s do a puzzle.", "nu":"Ɣɔ̱ɔ̱. Can lät kɛ pudhäl."},
                {"s": "Nyagogo", "side":"a", "en": "Doing a puzzle is boring!", "nu":"Lätni̱ pudhälä ɛ mi̱ ŋɔ̱ɔ̱ŋ lɔc nath!"},
                {"s": "Nyakuoth", "side":"b", "en": "Okay. Let\u2019s listen to music!.", "nu":"Can liɛŋ kɛ diit"},
                {"s": "Nyagogo", "side":"a", "en": "Listening to music is boring!", "nu":"Lieŋ tuaari̱ ŋɔ̱ŋɛ naath"},
                {"s": "Nyakuoth", "side":"b", "en": "Okay. Let\u2019s play a video game!", "nu":"Can ŋar vi̱di̱ö-kä ŋaar."},
                {"s": "Nyagogo", "side":"a", "en": "I want to play outside, not inside.", "nu":"Göörä ɣöö bä ŋar raar, ɛ /ci̱ mɔ a rɛc ɔ."},
                {"s": "Nyakuoth", "side":"b", "en": "Let\u2019s play with fireworks!", "nu":"Can ŋar kɛ mac ŋarä."},
                {"s": "Nyagogo", "side":"a", "en": "Playing with fireworks is dangerous.", "nu":"Ɛn ŋar kɛ mac ɛ mi̱ dee riɛk la̱t."},
                {"s": "Nyakuoth", "side":"b", "en": "Okay. Let\u2019s go to the park and play catch with Nyamataar.", "nu":"Can wä wi̱i̱ kuëër kä banɛ ŋar kɛ nuaat kɛɛl kɛ Nyamataar."},
                {"s": "Nyagogo", "side":"a", "en": "That is a great idea! ", "nu":"Ɛn nɔmɔ ɛ ca̱r mi̱ gɔa!"}
                
              ]
            }
          ],
          "discussion":[
            {"en":"What do you do when you are bored?","nu":"Ɛ ŋu mi̱ la lɛli̱ mi̱ ci̱ lɔcdu ŋɔ̱a̱a̱ŋ"},
            {"en":"What can you do outside?","nu":"Ɛ ŋu mi̱ deri̱ la̱t raar?"},
            {"en":"What can you do inside?","nu":"Ɛ ŋu mi̱ deri̱ la̱t rɛc ɔ?"},
            {"en":"What things are dangerous?","nu":"Kɛ ŋuuni̱ dee riɛk la̱t tɔ̱?"}
          ],
          "patterns":[
            {"en":"Listening to music is my hobby!","nu":"Lieŋ din ɛ ciaaŋ dä"},
            {"en":"Playing with fireworks is dangerous.","nu":"Ɛn ŋar kɛ mac ɛ mi̱ dee riɛk la̱t."},
            {"en":"Eating fruit is healthy","nu":"Ca̱m dɛɛyni̱ jiɛn tëë pual pua̱a̱ny."},
            {"en":"Practicing English helps me to get good grade.","nu":"Ɛn ŋi̱i̱cni̱ kärɔa kɛ thok kaway luäkɛ ɣä kɛ jek grade-ä mi̱ gɔaa."},
            {"en":"Writing homework is boring.","nu":"Gɔ̱a̱r la̱tciëŋä ɛ mi̱ ŋɔ̱ɔ̱ŋ naath."},
            {"en":"Watching TV is not very fun.","nu":"Guiec TV-kä /cɛ ken /cɛ gɔaa."},
            {"en":"Reading comic books is one of my hobbies","nu":"Kuën buɔkni̱ ca̱a̱pni̱ ɛ kɛl kä ciɛŋ kä."}
          ]
        },
        {
          "number":22,
          "title":"Camping Trip",
          "dialogues":[
            {
              "exchanges":[
            { "s": "Nyawang", "side": "a", "en": "Do you enjoy drawing picture?", "nu": "Ji̱n jeki̱ gɔɔydɛ ɛn thuɔ̱r thurɛni̱" },
            { "s": "Nyabhan", "side": "b", "en": "Yes, I do. Drawing pictures is my favorite hobby.", "nu": "Ɣää, jëkä jɛ. Thuɔ̱r thurɛni̱ ɛ la̱tdä mi̱ nhɔakä." },
            { "s": "Nyawang", "side": "a", "en": "What kind of things do you like to draw?", "nu": "Kɛ ŋuuni̱ nhɔki̱ thuɔ̱riɛn mɔ?" },
            { "s": "Nyabhan", "side": "b", "en": "I like to draw houses, trees, and animals. Would you like to see my sketch book?", "nu": "La nhɔakä thuɔ̱r ciëëni̱ kɛnɛ jiɛn, kɛ ley. Deri̱ bok thurä dä guic?" },
            { "s": "Nyawang", "side": "a", "en": "Sure. Wow! You can draw very well! This dolphin looks like a real dolphin!", "nu": "Ɛ puc. Ööw! Luäŋi̱ thuɔ̱r ɛ gɔaa. Dɔlpin (rec) ɛmɛ cetdɛ ni̱ kɛ dɔlpin in thuɔ̱k thuɔ̱k." },
            { "s": "Nyabhan", "side": "b", "en": "Thank you. I like to practice drawing every day after I do my homework. My parents say that I have a lot of talent.", "nu": "Luɔ̱cä ji̱ tɛ̈thlɔaac. La nhɔakä ɣöö bä rɔ dä com kɛ thuɔ̱r ni ciaŋ kɛ kɔr la̱t la̱tciëŋ dä. Diëëthkä ɛ kɛni̱ ɛ ɣän ram te pɛ̈l la̱t duɔ̱rä." },
            { "s": "Nyawang", "side": "a", "en": "I agree with your parents. You are a talented artist.", "nu": "Ma̱tdä kɛ diëëthku. Ɛ ji̱n ram te pɛ̈l la̱t duɔ̱rä." }
          ]
            }
          ],
          "discussion":[
            { "en": "What is your favorite hobby?", "nu": "Ɛ ŋu la la̱t ciɛŋä du?" },
            { "en": "What do you practice doing? Are you talented?", "nu": "Ɛ ŋu la comi̱ rɔ kɛ lätni̱ jɛ? Ji̱n ti̱i̱ kɛ ŋäc luäŋä la̱t duɔ̱rä?" },
            { "en": "What do your parents say about you?", "nu": "Ɛ ŋu la diëëthku jɛ a laar kɛ kui̱ du?" }
          ],
          "patterns":[
           { "en": "Jack reads a book every day.", "nu": "Jak kuɛnɛ buɔkni̱ ni ciaŋ." },
           { "en": "My grandparents agree with my parents.", "nu": "Day dayni̱ mätkɛ kɛ diëthkä" },
           { "en": "Nyabol and Nyaduoth practice piano every afternoon.", "nu": "Nyabol kɛnɛ Nyɛduɔth la cuɔmkɛ rɔ̱ kɛ puɔ̱t pianö kɛ cäŋ däär ni ciaŋ." },
           { "en": "Listening to music helps me go to sleep.", "nu": "Lieŋ din jakɛ raan kä wä ni̱n." },
           { "en": "Playing tennis is Bang’s hobby.", "nu": "Ŋar tinnɛthä ɛ Buŋ baŋ." },
           { "en": "Nyaluak draws pictures in her sketch book.", "nu": "Nyɛluaak thurɛ thurɛni̱ rɛy buɔk thuräkä dɛ." },
           { "en": "Pal walks to convenience store to buy instant noodles.", "nu": "Pal wëë kä thuk in tɔt kɛ ɣöö bɛ kɔk kɛ nudäl-ni̱." },
           { "en": "Jany thinks history book are interesting.", "nu": "Ja̱ny carɛ jɛ i̱ buɔkni̱ di̱kturi̱ kɛ ti̱ gɔw ɛlɔ̱ŋ." },
           { "en": "Can I borrow your English book, please?", "nu": "Cä bok du dee naŋ, la̱ŋä ji̱?" },
           { "en": "Jal said a funny joke in school today.", "nu": "Ci̱ ja̱l muɔŋ dɔaali̱ lat duel gɔ̱rä ɛn walɛ." }
          ]
        }
      ]
    },
    {
      "number": 4,
      "title": "Everyday Fun",
      "local_title": "Nyin Tɛthä Ciaŋ Ciaŋ",
      "lessons": [
        {
          "number": 23,
          "title": "The Birthday Song",
          "emoji": "🎂",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Nyaluaal",
                  "side": "a",
                  "en": "Guess what! Today is my birthday! My parents will give me a cake and ice cream tonight! And they will also sing the Happy Birthday song and give me some gifts!",
                  "nu": "Ŋäci̱ ŋu! Ɛn walɛ ɛ cäŋ däpä dä! Diëëthkä bi kɛ ɣä moc kɛ këk kɛnɛ Iath-krim ɛn thiaaŋni̱! Kä bi kɛ kɛt kɛ Dit Ca̱ŋ Däpä kä bikɛ ɣä moc kɛ muc!"
                },
                {
                  "s": "Panom",
                  "side": "b",
                  "en": "I’ll sing the Happy Birthday to you!",
                  "nu": "Bä ji̱ kët Dit Ca̱ŋ Däpä!"
                },
                {
                  "s": "Nyaluaal",
                  "side": "a",
                  "en": "Thanks!",
                  "nu": "Ci̱ lɔc dä tɛɛth!"
                },
                {
                  "s": "Panom",
                  "side": "b",
                  "en": "Happy Birthday to you!<br>You live in a zoo!<br>You look like a monkey<br>And you smell like one too!",
                  "nu": "A lɔcdu tɛth kɛ Cäŋ däpä du!<br>Ji̱n cieŋi̱ gua̱th leyni̱!<br>Ce̱tdi̱ ni kɛ gɔɔk!<br>Ŋuänyi̱ cetni̱ kɛ kɛl bä!"
                },
                {
                  "s": "Nyaluaal",
                  "side": "a",
                  "en": "That’s not a nice song!",
                  "nu": "Ɛn nɔmɔ /ciɛ dit mi̱ gɔaa!"
                },
                {
                  "s": "Panom",
                  "side": "b",
                  "en": "I am Just kidding! I like to tease you.",
                  "nu": "Muɔŋ ni̱ ɣän! La nhɔakä ɣöö bä ji̱ lɛŋ."
                },
                {
                  "s": "Nyaluaal",
                  "side": "a",
                  "en": "You are a mean boy!",
                  "nu": "Ɛ ji̱n dho̱o̱l mi nyieth nyieth!"
                }
              ]
            }
          ],
          "discussion": [
            {
              "en": "When is your birthday?",
              "nu": "Cäŋ däpä du ɛ nɛy?"
            },
            {
              "en": "What English songs can you sing?",
              "nu": "Ɛ dit thuɔk kaway in diɛn deri̱ kɛt?"
            },
            {
              "en": "What was the last gift that you got?",
              "nu": "Muc ëë ci̱ jek kɛ jɔak ɛ ŋu?"
            },
            {
              "en": "What do you do on your birthday?",
              "nu": "Ɛ ŋu la lɛli̱ kɛ cäŋ däpä du?"
            },
            {
              "en": "Do you like to tease your friends?",
              "nu": "La nhɔki̱ lëŋ mäthni̱ ku?"
            }
          ],
          "patterns": [
            {
              "en": "This car is new.",
              "nu": "Thurbil ɛmɛ ɛ mi̱ pay ben raar."
            },
            {
              "en": "She is a funny girl.",
              "nu": "Jɛn ɛ nyam mi̱ gua̱n ca̱a̱pni̱."
            },
            {
              "en": "Paluath is tall, but Nyaliep is short.",
              "nu": "Paluath bäärɛ, kuɛ la ɣöö Nyɛliep ciɛkɛ."
            },
            {
              "en": "The new car is very clean.",
              "nu": "Thurbil in pay ben ɛ mi gɔaaɛ ɛlɔ̱ŋ."
            },
            {
              "en": "The fast rabbit played with the slow turtle.",
              "nu": "Pɛl pɛl mi puɔl puɔl cɛ ŋar kɛ kuɛ̈ɛ̈t mi̱ niy niy."
            }
          ]
        },
        {
          "number": 24,
          "title": "The Fridge",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Bhan",
                  "side": "a",
                  "en": "What are you doing, Jock?",
                  "nu": "Ɛ ŋu lätdi̱ mɔ, Jɔk?"
                },
                {
                  "s": "Jock",
                  "side": "b",
                  "en": "I just finished my homework. Now I want to eat something.",
                  "nu": "Payä thuɔ̱k kɛ la̱t la̱tciëŋ dä. Täämɛ göörä ɣöö bä duɔ̱ɔ̱r cam."
                },
                {
                  "s": "Bhan",
                  "side": "a",
                  "en": "What do you want to eat?",
                  "nu": "Ɛ le̱ŋu go̱o̱ri̱ ca̱mdɛ?"
                },
                {
                  "s": "Jock",
                  "side": "b",
                  "en": "I’m not sure. I want to eat pancakes, but I don’t know how to cook them.",
                  "nu": "Cä jɛ ŋäc. Göörä mieth kɛ pankëkni̱, dundɛ ɣöö cä tha̱t diɛn ŋäc."
                },
                {
                  "s": "Bhan",
                  "side": "a",
                  "en": "Let’s look in your refrigerator. Maybe there is something easy to cook.",
                  "nu": "Can rɛy talaja du guic. Dɔ̱ŋ tëë kɛ mi̱ thia̱k dɛ."
                },
                {
                  "s": "Jock",
                  "side": "b",
                  "en": "Look, we have some sausage. Sausages are easy to cook.",
                  "nu": "Guicɛ, te kɔn kɛ thɔthëg. Thɔthëj-ni̱ kɛ ti̱ thia̱k tha̱liɛn."
                },
                {
                  "s": "Bhan",
                  "side": "a",
                  "en": "Ok. Let’s eat sausage!",
                  "nu": "Gɔaaɛ. Can mi̱th kɛ thɔthëj!"
                }
              ]
            }
          ],
          "discussion": [
            {
              "en": "What is easy to cook? How do you cook it?",
              "nu": "Ɛ ŋu thia̱k tha̱tdɛ? La thali̱ jɛ i̱di̱?"
            },
            {
              "en": "What is in your refrigerator?",
              "nu": "Ɛ ŋu te rɛy talaja-kä du?"
            },
            {
              "en": "What is your favorite food? Are there any foods you don’t like?",
              "nu": "Kuän in la nhɔki̱ ɛ le̱ŋu? Tëë kɛ kuan ti̱ ci̱ go̱r?"
            },
            {
              "en": "What do you do after you finish your homework?",
              "nu": "Ɛ le̱ŋu la lätdi̱ kɛ kɔr kä mi̱ ci̱ thuɔ̱k kɛ la̱tciëŋ du?"
            }
          ]
        },
        {
          "number": 25,
          "title": "My Secret",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Chan",
                  "side": "a",
                  "en": "Hey Puot, Can I tell you a secret.",
                  "nu": "Nërä ji̱ Puɔ̱t, Dëë ji̱ la̱r tɛ̱̈ɛ̱̈."
                },
                {
                  "s": "Puot",
                  "side": "b",
                  "en": "Sure, I won’t tell anybody.",
                  "nu": "Ɛ puc, Thiɛlɛ ram bä la̱r ɛ."
                },
                {
                  "s": "Chan",
                  "side": "a",
                  "en": "You have to promise not to tell anybody.",
                  "nu": "Yac rɔdu i̱ /ci ɛ bi̱ la̱r raan."
                },
                {
                  "s": "Puot",
                  "side": "b",
                  "en": "OK. I promise not to tell anybody.",
                  "nu": "Gɔaaɛ. Yacä rɔ /cä jɛ bi̱ la̱r raan."
                },
                {
                  "s": "Chan",
                  "side": "a",
                  "en": "Can I really trust you?",
                  "nu": "Dëë ji̱ ŋäth ɛ puc?"
                },
                {
                  "s": "Puot",
                  "side": "b",
                  "en": "Yes, you can trust me. Tell your secret!",
                  "nu": "Jöö, Deri̱ ɣä ŋäth. Lat tɛ̱̈ɛ̱̈ du!"
                },
                {
                  "s": "Chan",
                  "side": "a",
                  "en": "Ok. I don’t brush my teeth in the morning. I pretend to brush my teeth, but I don’t.",
                  "nu": "Ɣɔ̱ɔ̱ gɔaa. /Cä lɛc kä la tuɔthä kɛ run waŋ. La lɛ̈lä rɔ i̱ tuɔthä lɛc kä, kä /cä kɛ tuoth."
                },
                {
                  "s": "Puot",
                  "side": "b",
                  "en": "That’s disgusting! I’m going to tell my mother!",
                  "nu": "Ɛn nɔmɔ ɛ duŋ nyiethä! Bä wä la̱r maar!"
                }
              ]
            }
          ],
          "discussion": [
            {
              "en": "Who do you trust?",
              "nu": "Ɛ ŋa ŋäthi̱ mɔ?"
            },
            {
              "en": "What do you think is disgusting?",
              "nu": "Ɛ ŋu cari̱ i̱ mɔ duŋ nyiethä?"
            },
            {
              "en": "How often do you brush your teeth?",
              "nu": "La tuothi̱ lɛc ku kä di̱?"
            },
            {
              "en": "What is Chan’s secret? Do you think it is disgusting?",
              "nu": "Tɛ̱̈ɛ̱̈ Caan ɛ ŋu? Guic i̱ jɛ i̱ ɛ duŋ nyiethä?"
            }
          ],
          "activity":
            {
            "en": "Play a game: Pretend to be an animal or person, and the class has to guess which animal or person you are. <br> Ŋarɛ ŋar: Lɛl rɔ ɛ la ley kiɛ raan, kä buɔ̱n ji̱ ŋi̱i̱cä ba jɛ mar ɛn ley kiɛ ram ram in la ji̱n ɔ."
          }
          
        },
        {
          "number": 26,
          "title": "Haircut",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Jany",
                  "side": "a",
                  "en": "Do you think I need a haircut?",
                  "nu": "Guici̱ ɛ dëë miem kä mut."
                },
                {
                  "s": "Riek",
                  "side": "b",
                  "en": "Yeah, your hair is too long. You should go to the barber shop near my house. It’s not expensive.",
                  "nu": "Ɣää, miem ku bärkɛ ɛ lɔ̱ŋ. Deri̱ wä luaak raam in la mut miem thiäkä dhɔaar ä. /Ci̱ yio̱w kɛ ŋuan."
                },
                {
                  "s": "Jany",
                  "side": "a",
                  "en": "I don’t have any money. Can I borrow some money from you?",
                  "nu": "Thiɛlɛ ɣä yio̱w. Dëë dën kɛ yi̱o̱w kä ji̱?"
                },
                {
                  "s": "Riek",
                  "side": "b",
                  "en": "I don’t have any money, either. I’m broke.",
                  "nu": "Thiɛlɛ ɣä yi̱o̱w. Cä waaŋ."
                },
                {
                  "s": "Jany",
                  "side": "a",
                  "en": "Can you give a haircut?",
                  "nu": "Deri̱ wi̱c mut?"
                },
                {
                  "s": "Riek",
                  "side": "b",
                  "en": "Okay. I will borrow my mother’s scissors and give you a nice haircut.",
                  "nu": "Gɔaaɛ. Bä ŋuuk maar nööŋ kä bä wi̱c du mut a gɔaa."
                },
                {
                  "s": "Jany",
                  "side": "a",
                  "en": "No way! I was just kidding! That’s too dangerous!",
                  "nu": "/Cɛ dee tuɔk! Muɔɔŋni̱ ɣän! Ɛn nɔmɔ derɛ riɛk la̱t!"
                }
              ]
            }
          ],
          "discussion": [
            {
              "en": "Who cuts your hair?",
              "nu": "Ɛ ŋa la mut miem ku?"
            },
            {
              "en": "Is it safe or dangerous to cut your friend’s hair?",
              "nu": "Ɛ duŋ malä kiɛ ɛ riɛk ɛn ɣöö muti̱ miem määth du?"
            },
            {
              "en": "What are some things that are expensive?",
              "nu": "Kɛ tin kiɛn ŋuan yio̱w kiɛn?"
            }
          ]
        },
        {
          "number": 27,
          "title": "Paper Airplanes",
          "emoji": "✈️",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Gatluak",
                  "side": "a",
                  "en": "What are you doing, Gatdet?",
                  "nu": "Ɛ ŋu lätdi̱ mɔ, Gatluak?"
                },
                {
                  "s": "Gatdet",
                  "side": "b",
                  "en": "I am using my new computer. My grandmother wants me to learn how to use a computer.",
                  "nu": "Ta̱a̱ tuanyä ni̱ kämputɛrä dä min pay ben raar. Madɔɔŋ go̱o̱rɛ ɣöö bä rɔ ŋieec kɛ ta̱a̱ tuanyni̱ kämputɛrä."
                },
                {
                  "s": "Gatluak",
                  "side": "a",
                  "en": "Is using a computer difficult?",
                  "nu": "Ɛn tuanyni̱ kämputɛrä kuɛ buɔ̱m?"
                },
                {
                  "s": "Gatdet",
                  "side": "b",
                  "en": "It’s a little difficult, but I think it is fun.",
                  "nu": "Jɛn bumɛ ɛ määth, kuɛ la ɣöö guiɛcä jɛ ɛ mi jak lɔc nath tɛth ."
                },
                {
                  "s": "Gatluak",
                  "side": "a",
                  "en": "Can you go outside and play?",
                  "nu": "Deri̱ wä ŋar raar?"
                },
                {
                  "s": "Gatdet",
                  "side": "b",
                  "en": "Yeah, what do you want to do?",
                  "nu": "Ɣää, Ɛ ŋu go̱ri̱ i̱ bi̱ la̱t ɔ?"
                },
                {
                  "s": "Gatluak",
                  "side": "a",
                  "en": "I want to go to the park and climb tall tree. We can hide in the tree and throw paper airplanes.",
                  "nu": "Göörä ɣöö bä wä kue̱e̱r kä bä jiath mi̱ bäär kɔt. Dee kɔn rɔ tɔ̱w rɛy jiaath kä yuor kɔn ria̱th nhiali̱ wargakni̱."
                },
                {
                  "s": "Gatdet",
                  "side": "b",
                  "en": "That’s good idea. Do you have extra paper?",
                  "nu": "Ɛ ca̱r mi gɔaa! Ti̱i̱ kɛ warɛgak mi̱ dɔ̱ŋ?"
                },
                {
                  "s": "Gatluak",
                  "side": "a",
                  "en": "Yeah, I will bring my old English notebook. We can use that paper.",
                  "nu": "Ɣää, bä wargak buɔkgɔ̱rä thuɔk kawayni̱ dä ëë wal nööŋ. Dee kɔn lät kɛ wargak ɛmɔ."
                },
                {
                  "s": "Gatdet",
                  "side": "b",
                  "en": "Ok! Let’s go!",
                  "nu": "Gɔaaɛ! Can wä!"
                }
              ]
            }
          ],
          "discussion": [
            {
              "en": "What is Gatdet doing?",
              "nu": "Gatdeet tëë lät ŋukä?"
            },
            {
              "en": "How do you make a paper airplane?",
              "nu": "La lätdi̱ riey nhial wargakä i̱di̱?"
            },
            {
              "en": "What do you think is difficult?",
              "nu": "Ɛ ŋu guici̱ i̱ bum ɔ?"
            },
            {
              "en": "What can you do on a computer?",
              "nu": "Ɛ ŋu mi̱ deri̱ la̱t kä kämputɛr?"
            }
          ],
          "patterns": [
            {
              "en": "Using a computer is difficult.",
              "nu": "Tuanyni̱ kämputɛrä bumɛ."
            },
            {
              "en": "Paper airplanes are fun.",
              "nu": "Ria̱th nhiali̱ wargakni̱ tɛ̈thkɛ lo̱c nath."
            },
            {
              "en": "I want to buy that new red car.",
              "nu": "Ɣän göörä kɔk kɛ thurbil ɛ dɛ̈ɛ̈r ɛmɔ ɛ pay raar mɔ."
            },
            {
              "en": "We can use the old paper in my English notebook.",
              "nu": "Dënɛ ŋar kɛ wargak buɔk gɔ̱rä thuɔk kawayni̱ dä ëë wal."
            },
            {
              "en": "The video game is expensive because it is new.",
              "nu": "Ɛ vi̱di̱ö ŋarä tëë yio̱w ti̱ ŋuan kɛ ɣöö jɛn ɛ mi̱ pay ben raar."
            },
            {
              "en": "Airplanes are fast, but boats are slow.",
              "nu": "Ria̱th nhiali̱ kɛ pual pual, kä ria̱th yiëër kɛ dal daal."
            },
            {
              "en": "Don’t draw disgusting pictures!",
              "nu": "/Cu thurɛ kɛ thurɛ ni̱ ti̱ /ci̱ gɔw!"
            },
            {
              "en": "That picture looks like a real tiger!",
              "nu": "Ɛn thurɛ nɔmɔ ce̱tdɛ ni̱ kɛ kuac in thuɔ̱k thuɔ̱k!"
            },
            {
              "en": "I think Math is Easy.",
              "nu": "Guiɛcä jɛ bok kuɛ̈ɛ̈ni̱ thia̱kɛ."
            },
            {
              "en": "The expensive, new car is very fast.",
              "nu": "Thurbil in di̱i̱t kök dɛ, in pay ben raar pɛ̈thɛ ɛlɔ̱ŋ."
            }
          ]
        },
        {
          "number": 28,
          "title": "Fly Away!",
          "emoji": "🛫",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Nyabuath",
                  "side": "a",
                  "en": "Hey, Liep! Where are you going for your summer vacation?",
                  "nu": "Ɣëy, Liep! Bi̱ wä winith kɛ kui̱ lɔ̱ŋä du kɛ mäy?"
                },
                {
                  "s": "Liep",
                  "side": "b",
                  "en": "I am going to travel to Taiwan with my parents. I get to fly across the Pacific Ocean in a big airplane!",
                  "nu": "Bä wä kä Tay-wan kɔnɛ maar kɛ gua̱r. Bä ja̱l kɛ nhial kɛ wi̱c Yiëër Pathipik rɛy riey nhial mi̱ di̱i̱t."
                },
                {
                  "s": "Nyabuath",
                  "side": "a",
                  "en": "Aren’t you scared to fly?",
                  "nu": "Ji̱n ci̱ dual kɛ ja̱l kɛ nhial?"
                },
                {
                  "s": "Liep",
                  "side": "b",
                  "en": "No way! I think flying is fun!",
                  "nu": "Cɛ dee tuɔɔk! Guiɛcä jɛ ja̱l kɛ nhial jakɛ lɔc nath kä tɛth."
                },
                {
                  "s": "Nyabuath",
                  "side": "a",
                  "en": "Not me! I would rather take a boat.",
                  "nu": "Ɛ ɣöö ciɛ ɣän! Dëë ja̱l kɛ riey yiëër."
                },
                {
                  "s": "Liep",
                  "side": "b",
                  "en": "But airplanes are faster than boats. Boats are slow!",
                  "nu": "Kuɛ la ɣöö ria̱th nhiali̱ puɔl ni kɛn kä ria̱th yiëër. Ria̱th yiëër kɛ niɛy niɛy!"
                },
                {
                  "s": "Nyabuath",
                  "side": "a",
                  "en": "That’s true, but boats can’t fall out of the sky!",
                  "nu": "Ɛn nɔmɔ ɛ thuɔ̱k, kuɛ la ɣöö ri̱a̱th yiëër /ci̱kɛ dee pɛ̈ɛ̈n!"
                }
              ]
            }
          ],
          "discussion": [
            {
              "en": "Are you scared to fly? Why? Why not?",
              "nu": "Duali̱ kɛ ja̱l nhial? Duali̱ kɛ ɣöö di̱? Ci̱ dual kɛ ɣöö di̱?"
            },
            {
              "en": "Would you rather take a boat or an airplane?",
              "nu": "Deri̱ ja̱l kɛ riäy yiëër kiɛ riey nhial?"
            },
            {
              "en": "What are some other ways to travel?",
              "nu": "kɛ tin tith la dup ja̱l tin kɔ̱kiɛn?"
            }
          ]
        },
        {
          "number": 29,
          "title": "Trashcan Duoth",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Maliah",
                  "side": "a",
                  "en": "Why are you hiding in the trashcan, Duoth?",
                  "nu": "Ɛ ŋu tɔ̱ɔ̱wi̱ rɔ rɛy duŋä di̱rä jiäkni̱, Duɔth?"
                },
                {
                  "s": "Duoth",
                  "side": "b",
                  "en": "I’m hiding from my little brother.",
                  "nu": "Tɔ̱a̱wä rɔ kɛ dämaar in tɔt."
                },
                {
                  "s": "Maliah",
                  "side": "a",
                  "en": "Are you playing a game?",
                  "nu": "Ta̱yɛ ŋarä?"
                },
                {
                  "s": "Duoth",
                  "side": "b",
                  "en": "No, he is very angry because I stole his candy.",
                  "nu": "Ɣëy, Jɛn gakɛ ɛ lɔ̱ŋ kö cä alawa dɛ kual."
                },
                {
                  "s": "Maliah",
                  "side": "a",
                  "en": "I’m confused, Duoth. You are bigger and older than him. Why are you afraid of him?",
                  "nu": "Gäyɛ wi̱c dɛ, Duɔth. Di̱tni̱ ji̱n kä di̱tni̱ ji̱n diëëth kä jɛ. Ɛ ŋu duali̱ kɛ jɛ?"
                },
                {
                  "s": "Duoth",
                  "side": "b",
                  "en": "Because he is angry! He wants to hit me with a chair.",
                  "nu": "Kö jɛn gakɛ! Kä go̱o̱rɛ ɣöö yɔ̱tdɛ ɣä kɛ kɔm."
                },
                {
                  "s": "Maliah",
                  "side": "a",
                  "en": "Then you shouldn’t steal his candy!",
                  "nu": "Kä ci̱ alawa dɛ dee kual!"
                }
              ]
            }
          ],
          "discussion": [
            {
              "en": "Why is Duoth hiding in a trashcan?",
              "nu": "Ɛ ŋu tɔ̱ɔ̱w Duɔth rɔ kɛ jɛ mɔ?"
            },
            {
              "en": "Why shouldn’t you steal things?",
              "nu": "Ɛ ŋu ci ŋɔak la kuali̱"
            },
            {
              "en": "Where is your favorite hiding place?",
              "nu": "Ɛ gua̱mith la gua̱a̱th tɔ̱wä du min nhɔki̱?"
            },
            {
              "en": "What is another word for “afraid”?",
              "nu": "“dual” riet dɛ min dɔ̱diɛn ɛ ŋu?"
            }
          ]
        },
        {
          "number": 30,
          "title": "Maps",
          "emoji": "🗺️",
          "dialogues": [
            {
              "exchanges": [
                {
                  "s": "Pal",
                  "side": "a",
                  "en": "Hey, Changkuoth! What are you doing?",
                  "nu": "Ɣɛy, Cäŋkuɔth! Ɛ le̱e̱ŋu lɛli̱?"
                },
                {
                  "s": "Changkuoth",
                  "side": "b",
                  "en": "I am reading my new book. It has many maps and many interesting stories.",
                  "nu": "Ta̱a̱ kuenä kɛ bok dä min pay ben raar. Tëë kɛ thurɛ ni̱ ti̱ ŋuan kanɛ Cäätni̱ ti gɔw."
                },
                {
                  "s": "Pal",
                  "side": "a",
                  "en": "That is a thick book. Does it have a map of Taiwan?",
                  "nu": "Ɛ nɔmɔ ɛ bok mi̱ del del. Tëkɛ thurɛ Taiwan?"
                },
                {
                  "s": "Changkuoth",
                  "side": "b",
                  "en": "Yes, it has a map of Taiwan and a map of China.",
                  "nu": "Ɣääy, Tëë kɛ thurɛ wec Taywan kɛnɛ thurɛ wec Cayna."
                },
                {
                  "s": "Pal",
                  "side": "a",
                  "en": "Does it have a map of America?",
                  "nu": "Tëë kɛ thurɛ wec Mɛrkɛm?"
                },
                {
                  "s": "Changkuoth",
                  "side": "b",
                  "en": "Yes, it has a map of North America and South America.",
                  "nu": "Ɣää, tëë kɛ thurɛ Rööl Caam Mɛrkɛm kɛnɛ Cuec Mɛrkɛm."
                },
                {
                  "s": "Pal",
                  "side": "a",
                  "en": "What countries are in North America?",
                  "nu": "Kɛ wi̱i̱ ti kiɛn te kä Cam Mɛrkɛm?"
                },
                {
                  "s": "Changkuoth",
                  "side": "b",
                  "en": "Canada, the United States, and Mexico are in North America.",
                  "nu": "Ka-na-da, Yu-nai-tid Ith-tëdth, kɛ Mɛk-thi-kö kaa rɛy Caam Mɛrkɛm."
                },
                {
                  "s": "Pal",
                  "side": "a",
                  "en": "How many countries are in South America?",
                  "nu": "Kɛ wi̱i̱ da̱ŋdi̱ te Cueec Mɛrkɛm?"
                },
                {
                  "s": "Changkuoth",
                  "side": "b",
                  "en": "I am not sure. There are many countries in South America. The biggest country in South America is Brazil.",
                  "nu": "Cä kɛ ŋäc. Tëë wi̱i̱ ti̱ ŋuan Cueec Mɛrkɛm. Wec in di̱tni̱ jɛn cueec Mɛrkɛm ɛ Bradhi̱l."
                }
              ]
            }
          ]
        }
      ]
    }
  ]
}

def extract_pairs(data):
    translation_pairs = []
    for unit in data.get("units", []):
        for lesson in unit.get("lessons", []):
            for dialogue in lesson.get("dialogues", []):
                for exchange in dialogue.get("exchanges", []):
                    en, nu = exchange.get("en", "").strip(), exchange.get("nu", "").strip()
                    if en and nu:
                        translation_pairs.append((en, nu))
            for item in lesson.get("discussion", []):
                en, nu = item.get("en", "").strip(), item.get("nu", "").strip()
                if en and nu:
                    translation_pairs.append((en, nu))
            for item in lesson.get("patterns", []):
                en, nu = item.get("en", "").strip(), item.get("nu", "").strip()
                if en and nu:
                    translation_pairs.append((en, nu))
    return translation_pairs

pairs = extract_pairs(book_data)

output_file = "output_translations.txt"
with open(output_file, "w", encoding="utf-8") as f:
    for en, nu in pairs:
        f.write(f"{en} | {nu}\n")

print(f"Done! Extracted {len(pairs)} lines into {output_file}")