from flask import Flask, Blueprint, render_template,request,jsonify
from config import db
from models import House;
from sqlalchemy import func

# 创建蓝图，蓝图名称为index_page
index_page = Blueprint('index_page', __name__)

# 定义首页路由
@index_page.route('/')
def index():
    # 获取房源总量, count() 方法用于计算数据库中 House 表的总记录数
    house_total_num = House.query.count()
    # 获取最新房源6条, 按照发布时间降序排列，并限制结果为6条,order_by用于指定排序字段，desc()表示降序排列，limit(6)表示限制结果数量为6条
    house_new_list = House.query.order_by(House.publish_time.desc()).limit(6).all()
    # 获取热门房源4条, 按照浏览数量降序排列，并限制结果为4条
    house_hot_list = House.query.order_by(House.page_views.desc()).limit(4).all()

    # 默认渲染首页模板,模板变化赋值
    return render_template('index.html',total=house_total_num,new_list=house_new_list,hot_list=house_hot_list)


#查询关键词功能 给前端返回查询后的数据
@index_page.route('/search/keyword/', methods=['POST'])
def search_kw():
    kw = request.form['kw']  # 获取搜索的关键词
    info = request.form['info']  # 获取用户选择的搜索选项

    if info == '地区搜索':
        # 获取包含关键词的房源地址，按照地址分组并排序，获取最多的前9条数据, House.address.contains(kw筛选 address 包含关键词 kw 的记录（模糊匹配）。
        House_data = House.query.with_entities(House.address, func.count().label('num')).filter(House.address.contains(kw))

        result = House_data.group_by(House.address).order_by(func.count().desc()).limit(9).all()

        if result:
            data = [{'t_name': i[0], 'num': i[1]} for i in result]
            return jsonify({'code': 1, 'msg': '查询成功', 'data': data})
        else:
            return jsonify({'code': 0, 'msg': '暂无数据', 'data': []})

    elif  info == '户型搜索':
        House_data = House.query.with_entities(House.rooms, func.count().label('num')).filter(House.rooms.contains(kw))

        # 对查询结果进行分组、排序，并限制获取前9条
        result = House_data.group_by(House.rooms).order_by(func.count().desc()).limit(9).all()

        if result:
            data = [{'t_name': i[0], 'num': i[1]} for i in result]
            return jsonify({'code': 1, 'msg': '查询成功', 'data': data})
        else:
            return jsonify({'code': 0, 'msg': '暂无数据', 'data': []})
        
    # 如果未匹配到相关搜索条件
    return jsonify({'code': 0, 'msg': '无效的搜索类型', 'data': []})