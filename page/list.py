from flask import Flask, Blueprint, render_template
from models import House;
import math

# 创建蓝图，蓝图名称为index_page
list_page = Blueprint('list_page', __name__)

# 定义首页路由
@list_page.route('/list/pattern/<int:page>')
def index(page):
    # 获取房源总数
    house_total = House.query.count()

    # 计算页码数，向上取整 
    total_num = math.ceil(house_total / 10)

    # 查询每一页的数据  paginate两个参数，一个是当前页，一个每页显示的数量
    result = House.query.order_by(House.publish_time.desc()).paginate(page=page, per_page=10)


    # 默认渲染首页模板
    return render_template('list.html',page_num = result.page, house_list=result.items, total_num=total_num)

# 热门房源
@list_page.route('/list/hot_house/<int:page>')
def hot_list(page):

    house_total = House.query.count()

    total_num = math.ceil(house_total / 10)

    #按浏览量排序
    result = House.query.order_by(House.page_views.desc()).paginate(page=page, per_page=10)

    return render_template('list.html',page_num = result.page, house_list=result.items, total_num=total_num)