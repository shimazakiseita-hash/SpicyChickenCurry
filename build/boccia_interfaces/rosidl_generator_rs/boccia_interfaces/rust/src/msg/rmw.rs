#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__msg__Ball() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__msg__Ball__init(msg: *mut Ball) -> bool;
    fn boccia_interfaces__msg__Ball__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<Ball>, size: usize) -> bool;
    fn boccia_interfaces__msg__Ball__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<Ball>);
    fn boccia_interfaces__msg__Ball__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<Ball>, out_seq: *mut rosidl_runtime_rs::Sequence<Ball>) -> bool;
}

// Corresponds to boccia_interfaces__msg__Ball
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// 検出されたボール 1 個
///
/// 種類は「色」で表す。どちらの色が自分のチームかは boccia_game 側で決める
/// (court.yaml の team_color)。段階 2 以降で相手チームを入れるときもこのまま使える。

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct Ball {

    // This member is not documented.
    #[allow(missing_docs)]
    pub type_: u8,

    /// 追跡用の番号。フレームをまたいで同じボールなら同じ番号にする (追跡しない場合は 0)
    pub id: u32,

    /// ボールの中心位置。座標系は BallArray の header.frame_id (通常は base_link)
    pub position: geometry_msgs::msg::rmw::Point,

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
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__msg__Ball__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__msg__Ball__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for Ball {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__Ball__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__Ball__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__Ball__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for Ball {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for Ball where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/msg/Ball";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__msg__Ball() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__msg__BallArray() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__msg__BallArray__init(msg: *mut BallArray) -> bool;
    fn boccia_interfaces__msg__BallArray__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<BallArray>, size: usize) -> bool;
    fn boccia_interfaces__msg__BallArray__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<BallArray>);
    fn boccia_interfaces__msg__BallArray__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<BallArray>, out_seq: *mut rosidl_runtime_rs::Sequence<BallArray>) -> bool;
}

// Corresponds to boccia_interfaces__msg__BallArray
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// ある時刻に検出されたボールの一覧 (トピック /boccia/balls)
///
/// header.frame_id: ボール位置の座標系 (通常は base_link)
/// header.stamp:    元になったカメラ画像の時刻

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct BallArray {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,


    // This member is not documented.
    #[allow(missing_docs)]
    pub balls: rosidl_runtime_rs::Sequence<super::super::msg::rmw::Ball>,

}



impl Default for BallArray {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__msg__BallArray__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__msg__BallArray__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for BallArray {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__BallArray__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__BallArray__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__BallArray__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for BallArray {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for BallArray where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/msg/BallArray";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__msg__BallArray() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__msg__Score() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__msg__Score__init(msg: *mut Score) -> bool;
    fn boccia_interfaces__msg__Score__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<Score>, size: usize) -> bool;
    fn boccia_interfaces__msg__Score__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<Score>);
    fn boccia_interfaces__msg__Score__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<Score>, out_seq: *mut rosidl_runtime_rs::Sequence<Score>) -> bool;
}

// Corresponds to boccia_interfaces__msg__Score
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]

/// ジャックボールと各ボールの距離 (トピック /boccia/score)
///
/// 段階 2 以降の「どれだけ近づけたか」の評価や、強化学習の報酬の元にする。

#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct Score {

    // This member is not documented.
    #[allow(missing_docs)]
    pub header: std_msgs::msg::rmw::Header,

    /// ジャックボールが見つかっているか (false のときは以下の値は無効)
    pub jack_found: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub jack_position: geometry_msgs::msg::rmw::Point,

    /// ジャック以外のボールと、それぞれのジャックまでの水平距離 (同じ順番)
    pub balls: rosidl_runtime_rs::Sequence<super::super::msg::rmw::Ball>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub distances: rosidl_runtime_rs::Sequence<f32>,

    /// ジャックに一番近いボールの種類 (Ball.TYPE_*)
    pub closest_type: u8,

}



impl Default for Score {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__msg__Score__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__msg__Score__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for Score {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__Score__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__Score__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__msg__Score__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for Score {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for Score where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/msg/Score";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__msg__Score() }
  }
}


