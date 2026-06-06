from flask import Flask, render_template

app = Flask(__name__)

pet_images = [
    {
        'url': 'https://qcloud.dpfile.com/pc/Nlz58E1Ql3ZRyl94gMrn3piAYThVPQyJVX9ls7-X1Ehjlfzlnaa5mKt0DviN9Ogk.jpg',
        'title': '可爱猫咪',
        'description': '一只毛茸茸的可爱猫咪'
    },
    {
        'url': 'https://qcloud.dpfile.com/pc/Cvx06heHNwAKicHSqD1yho_e5eR2HU4AQpv5IyeSfMxdhzWFKOuIXowzVsir5tSo.jpg',
        'title': '呆萌小狗',
        'description': '一只呆萌可爱的小狗'
    },
    {
        'url': 'https://img2.baidu.com/it/u=1538619194,450600015&fm=253&app=138&f=JPEG?w=800&h=1200',
        'title': '俏皮小猫',
        'description': '一只俏皮可爱的小猫'
    },
    {
        'url': 'https://img1.baidu.com/it/u=3009263628,4139439784&fm=253&fmt=auto&app=138&f=JPEG?w=800&h=1062',
        'title': '可爱狗狗',
        'description': '一只温顺可爱的狗狗'
    }
]

@app.route('/')
def index():
    return render_template('index.html', images=pet_images)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8501, debug=True)
