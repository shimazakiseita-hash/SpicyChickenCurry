#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to boccia_interfaces__msg__Ball
/// 検出されたボール 1 個
///
/// 種類は「色」で表す。どちらの色が自分のチームかは boccia_game 側で決める
/// (court.yaml の team_color)。段階 2 以降で相手チームを入れるときもこのまま使える。

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct Ball {

    // This member is not documented.
    #[allow(missing_docs)]
    pub type_: u8,

    /// 追跡用の番号。フレームをまたいで同じボールなら同じ番号にする (追跡しない場合は 0)
    pub id: u32,

    /// ボールの中心位置。座標系は BallArray の header.frame_id (通常は base_link)
    pub position: geometry_msgs::msg::Point,

    /// 推定した直径 (分からなければ 0)
    pub diameter: f32,

    /// 検出の確からしさ 0.0〜1.0
    pub confidence: f32,

}

impl Ball {

    // This constant is not documented.
    #[allow(missing_docs)]
    pub const TYPE_UNKNOWN: u8 = 0;

    /// ジャックボール (白)
    pub const TYPE_JACK: u8 = 1;

    /// 赤チームのボール
    pub const TYPE_RED: u8 = 2;

    /// 青チームのボール
    pub const TYPE_BLUE: u8 = 3;

}


impl Default for Ball {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::Ball::default())
  }
}

impl rosidl_runtime_rs::Message for Ball {
  type RmwMsg = super::msg::rmw::Ball;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        type_: msg.type_,
        id: msg.id,
        position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.position)).into_owned(),
        diameter: msg.diameter,
        confidence: msg.confidence,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      type_: msg.type_,
      id: msg.id,
        position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.position)).into_owned(),
      diameter: msg.diameter,
      confidence: msg.confidence,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      type_: msg.type_,
      id: msg.id,
      position: geometry_msgs::msg::Point::from_rmw_message(msg.position),
      diameter: msg.diameter,
      confidence: msg.confidence,
    }
  }
}


// Corresponds to boccia_interfaces__msg__BallArray
/// ある時刻に検出されたボールの一覧 (トピック /boccia/balls)
///
/// header.frame_id: ボール位置の座標系 (通常は base_link)
/// header.stamp:    元になったカメラ画像の時刻

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct BallArray {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub balls: Vec<super::msg::Ball>,

}



impl Default for BallArray {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::BallArray::default())
  }
}

impl rosidl_runtime_rs::Message for BallArray {
  type RmwMsg = super::msg::rmw::BallArray;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        balls: msg.balls
          .into_iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
        balls: msg.balls
          .iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      balls: msg.balls
          .into_iter()
          .map(super::msg::Ball::from_rmw_message)
          .collect(),
    }
  }
}


// Corresponds to boccia_interfaces__msg__Score
/// ジャックボールと各ボールの距離 (トピック /boccia/score)
///
/// 段階 2 以降の「どれだけ近づけたか」の評価や、強化学習の報酬の元にする。

#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct Score {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::Header,

    /// ジャックボールが見つかっているか (false のときは以下の値は無効)
    pub jack_found: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub jack_position: geometry_msgs::msg::Point,

    /// ジャック以外のボールと、それぞれのジャックまでの水平距離 (同じ順番)
    pub balls: Vec<super::msg::Ball>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub distances: Vec<f32>,

    /// ジャックに一番近いボールの種類 (Ball.TYPE_*)
    pub closest_type: u8,

}



impl Default for Score {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::msg::rmw::Score::default())
  }
}

impl rosidl_runtime_rs::Message for Score {
  type RmwMsg = super::msg::rmw::Score;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Owned(msg.header)).into_owned(),
        jack_found: msg.jack_found,
        jack_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.jack_position)).into_owned(),
        balls: msg.balls
          .into_iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
        distances: msg.distances.as_slice().into(),
        closest_type: msg.closest_type,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        header: std_msgs::msg::Header::into_rmw_message(std::borrow::Cow::Borrowed(&msg.header)).into_owned(),
      jack_found: msg.jack_found,
        jack_position: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.jack_position)).into_owned(),
        balls: msg.balls
          .iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
        distances: msg.distances.as_slice().into(),
      closest_type: msg.closest_type,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      header: std_msgs::msg::Header::from_rmw_message(msg.header),
      jack_found: msg.jack_found,
      jack_position: geometry_msgs::msg::Point::from_rmw_message(msg.jack_position),
      balls: msg.balls
          .into_iter()
          .map(super::msg::Ball::from_rmw_message)
          .collect(),
      distances: msg.distances.into(),
      closest_type: msg.closest_type,
    }
  }
}


