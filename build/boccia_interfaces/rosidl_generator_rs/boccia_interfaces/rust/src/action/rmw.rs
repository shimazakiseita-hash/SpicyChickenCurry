
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_Goal() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_Goal__init(msg: *mut MoveBall_Goal) -> bool;
    fn boccia_interfaces__action__MoveBall_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Goal>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Goal>);
    fn boccia_interfaces__action__MoveBall_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Goal>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_Goal {
    /// 動かすボール (検出結果の Ball をそのまま入れる)
    pub ball: super::super::msg::rmw::Ball,

    /// 目標位置 (target_frame の座標系、z は無視してコート面に置く)
    pub target: geometry_msgs::msg::rmw::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub target_frame: rosidl_runtime_rs::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub mode: u8,

    /// 他のボール (動かすボール以外). アームはこれらを障害物として避け、
    /// 指が他のボールに当たらない手首の向きを選ぶ. 位置は ball と同じ座標系 (base_link)
    pub obstacles: rosidl_runtime_rs::Sequence<super::super::msg::rmw::Ball>,

}

impl MoveBall_Goal {

    // This constant is not documented.
    #[allow(missing_docs)]
    pub const MODE_PLACE: u8 = 0;


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const MODE_PUSH: u8 = 1;

}


impl Default for MoveBall_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_Goal__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_Goal() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_Result() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_Result__init(msg: *mut MoveBall_Result) -> bool;
    fn boccia_interfaces__action__MoveBall_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Result>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Result>);
    fn boccia_interfaces__action__MoveBall_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Result>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

}



impl Default for MoveBall_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_Result__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_Result where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_Result() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_Feedback__init(msg: *mut MoveBall_Feedback) -> bool;
    fn boccia_interfaces__action__MoveBall_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Feedback>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Feedback>);
    fn boccia_interfaces__action__MoveBall_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_Feedback>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub stage: rosidl_runtime_rs::String,

}



impl Default for MoveBall_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_Feedback__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_Feedback() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_FeedbackMessage__init(msg: *mut MoveBall_FeedbackMessage) -> bool;
    fn boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_FeedbackMessage>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_FeedbackMessage>);
    fn boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_FeedbackMessage>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::MoveBall_Feedback,

}



impl Default for MoveBall_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_FeedbackMessage() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_Goal() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_Goal__init(msg: *mut ThrowBall_Goal) -> bool;
    fn boccia_interfaces__action__ThrowBall_Goal__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Goal>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_Goal__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Goal>);
    fn boccia_interfaces__action__ThrowBall_Goal__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_Goal>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Goal>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_Goal
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_Goal {
    /// 投げるボール (ふつうはコートの外の「ボール置き場」にあるもの)
    pub ball: super::super::msg::rmw::Ball,

    /// 他のボール (つかみに行くときに避ける)
    pub obstacles: rosidl_runtime_rs::Sequence<super::super::msg::rmw::Ball>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub style: u8,

    /// 狙って投げるか. true なら target に落ちるように、投げ方などをサーバが決める
    pub aim: bool,

    /// 落としたい位置 (base_link. z は使わない)
    pub target: geometry_msgs::msg::rmw::Point,

    /// 投げる向き (base_link の x 軸から反時計回り. 根元の旋回関節の角度になる)
    pub direction: f64,

    /// 振る速さ (肩の関節の角速度. 速いほど遠くへ飛ぶ)
    pub swing_speed: f64,

    /// 指を開く角度 (この tilt の角度を通るときに開く. 0 = 腕が真上)
    pub release_tilt: f64,

    /// 指を開く指令を、計算した時刻よりこれだけ早く出す (指が開くまでの遅れを補う. 0 なら補わない)
    pub release_lead: f64,

}

impl ThrowBall_Goal {

    // This constant is not documented.
    #[allow(missing_docs)]
    pub const STYLE_OVERHAND: u8 = 0;


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const STYLE_UNDERHAND: u8 = 1;


    // This constant is not documented.
    #[allow(missing_docs)]
    pub const STYLE_AUTO: u8 = 2;

}


impl Default for ThrowBall_Goal {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_Goal__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_Goal__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_Goal {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Goal__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Goal__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Goal__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_Goal {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_Goal where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_Goal";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_Goal() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_Result() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_Result__init(msg: *mut ThrowBall_Result) -> bool;
    fn boccia_interfaces__action__ThrowBall_Result__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Result>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_Result__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Result>);
    fn boccia_interfaces__action__ThrowBall_Result__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_Result>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Result>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_Result
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: rosidl_runtime_rs::String,

    /// 指が実際に開き始めたときの tilt の角度 (release_tilt とのずれが、離すタイミングのずれ)
    pub actual_release_tilt: f64,

    /// 離した瞬間のボールの位置・速度から計算した、落ちる位置の予想 (base_link)
    /// (指が開く遅れなどを入れていないので、実際とは数 cm ずれる)
    pub predicted_landing: geometry_msgs::msg::rmw::Point,

    /// 実際に使った投げ方 (aim: true のときは、サーバが表から決めた値)
    pub style: u8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub direction: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub swing_speed: f64,


    // This member is not documented.
    #[allow(missing_docs)]
    pub release_tilt: f64,

    /// aim: true のとき、表から予想されるばらつき (目標からのずれの目安)
    pub expected_spread: f64,

}



impl Default for ThrowBall_Result {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_Result__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_Result__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_Result {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Result__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Result__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Result__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_Result {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_Result where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_Result";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_Result() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_Feedback() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_Feedback__init(msg: *mut ThrowBall_Feedback) -> bool;
    fn boccia_interfaces__action__ThrowBall_Feedback__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Feedback>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_Feedback__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Feedback>);
    fn boccia_interfaces__action__ThrowBall_Feedback__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_Feedback>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_Feedback>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_Feedback
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub stage: rosidl_runtime_rs::String,

}



impl Default for ThrowBall_Feedback {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_Feedback__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_Feedback__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_Feedback {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Feedback__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Feedback__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_Feedback__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_Feedback {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_Feedback where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_Feedback";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_Feedback() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_FeedbackMessage() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_FeedbackMessage__init(msg: *mut ThrowBall_FeedbackMessage) -> bool;
    fn boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_FeedbackMessage>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_FeedbackMessage>);
    fn boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_FeedbackMessage>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_FeedbackMessage>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_FeedbackMessage
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::super::action::rmw::ThrowBall_Feedback,

}



impl Default for ThrowBall_FeedbackMessage {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_FeedbackMessage__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_FeedbackMessage__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_FeedbackMessage {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_FeedbackMessage__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_FeedbackMessage {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_FeedbackMessage where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_FeedbackMessage";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_FeedbackMessage() }
  }
}




#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_SendGoal_Request__init(msg: *mut MoveBall_SendGoal_Request) -> bool;
    fn boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Request>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Request>);
    fn boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Request>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::MoveBall_Goal,

}



impl Default for MoveBall_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_SendGoal_Request() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_SendGoal_Response__init(msg: *mut MoveBall_SendGoal_Response) -> bool;
    fn boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Response>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Response>);
    fn boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_SendGoal_Response>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for MoveBall_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_SendGoal_Response() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_GetResult_Request__init(msg: *mut MoveBall_GetResult_Request) -> bool;
    fn boccia_interfaces__action__MoveBall_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_GetResult_Request>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_GetResult_Request>);
    fn boccia_interfaces__action__MoveBall_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_GetResult_Request>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for MoveBall_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_GetResult_Request() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__MoveBall_GetResult_Response__init(msg: *mut MoveBall_GetResult_Response) -> bool;
    fn boccia_interfaces__action__MoveBall_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_GetResult_Response>, size: usize) -> bool;
    fn boccia_interfaces__action__MoveBall_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<MoveBall_GetResult_Response>);
    fn boccia_interfaces__action__MoveBall_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<MoveBall_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<MoveBall_GetResult_Response>) -> bool;
}

// Corresponds to boccia_interfaces__action__MoveBall_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::MoveBall_Result,

}



impl Default for MoveBall_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__MoveBall_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__MoveBall_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for MoveBall_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__MoveBall_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for MoveBall_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for MoveBall_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/MoveBall_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__MoveBall_GetResult_Response() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_SendGoal_Request() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_SendGoal_Request__init(msg: *mut ThrowBall_SendGoal_Request) -> bool;
    fn boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Request>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Request>);
    fn boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Request>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_SendGoal_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::super::action::rmw::ThrowBall_Goal,

}



impl Default for ThrowBall_SendGoal_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_SendGoal_Request__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_SendGoal_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_SendGoal_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_SendGoal_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_SendGoal_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_SendGoal_Request where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_SendGoal_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_SendGoal_Request() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_SendGoal_Response() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_SendGoal_Response__init(msg: *mut ThrowBall_SendGoal_Response) -> bool;
    fn boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Response>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Response>);
    fn boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_SendGoal_Response>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_SendGoal_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::rmw::Time,

}



impl Default for ThrowBall_SendGoal_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_SendGoal_Response__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_SendGoal_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_SendGoal_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_SendGoal_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_SendGoal_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_SendGoal_Response where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_SendGoal_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_SendGoal_Response() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_GetResult_Request() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_GetResult_Request__init(msg: *mut ThrowBall_GetResult_Request) -> bool;
    fn boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Request>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Request>);
    fn boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Request>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Request>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_GetResult_Request
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::rmw::UUID,

}



impl Default for ThrowBall_GetResult_Request {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_GetResult_Request__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_GetResult_Request__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_GetResult_Request {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_GetResult_Request__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_GetResult_Request {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_GetResult_Request where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_GetResult_Request";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_GetResult_Request() }
  }
}


#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_GetResult_Response() -> *const std::ffi::c_void;
}

#[link(name = "boccia_interfaces__rosidl_generator_c")]
extern "C" {
    fn boccia_interfaces__action__ThrowBall_GetResult_Response__init(msg: *mut ThrowBall_GetResult_Response) -> bool;
    fn boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__init(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Response>, size: usize) -> bool;
    fn boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__fini(seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Response>);
    fn boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__copy(in_seq: &rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Response>, out_seq: *mut rosidl_runtime_rs::Sequence<ThrowBall_GetResult_Response>) -> bool;
}

// Corresponds to boccia_interfaces__action__ThrowBall_GetResult_Response
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]


// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[repr(C)]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::super::action::rmw::ThrowBall_Result,

}



impl Default for ThrowBall_GetResult_Response {
  fn default() -> Self {
    unsafe {
      let mut msg = std::mem::zeroed();
      if !boccia_interfaces__action__ThrowBall_GetResult_Response__init(&mut msg as *mut _) {
        panic!("Call to boccia_interfaces__action__ThrowBall_GetResult_Response__init() failed");
      }
      msg
    }
  }
}

impl rosidl_runtime_rs::SequenceAlloc for ThrowBall_GetResult_Response {
  fn sequence_init(seq: &mut rosidl_runtime_rs::Sequence<Self>, size: usize) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__init(seq as *mut _, size) }
  }
  fn sequence_fini(seq: &mut rosidl_runtime_rs::Sequence<Self>) {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__fini(seq as *mut _) }
  }
  fn sequence_copy(in_seq: &rosidl_runtime_rs::Sequence<Self>, out_seq: &mut rosidl_runtime_rs::Sequence<Self>) -> bool {
    // SAFETY: This is safe since the pointer is guaranteed to be valid/initialized.
    unsafe { boccia_interfaces__action__ThrowBall_GetResult_Response__Sequence__copy(in_seq, out_seq as *mut _) }
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_GetResult_Response {
  type RmwMsg = Self;
  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> { msg_cow }
  fn from_rmw_message(msg: Self::RmwMsg) -> Self { msg }
}

impl rosidl_runtime_rs::RmwMessage for ThrowBall_GetResult_Response where Self: Sized {
  const TYPE_NAME: &'static str = "boccia_interfaces/action/ThrowBall_GetResult_Response";
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_message_type_support_handle__boccia_interfaces__action__ThrowBall_GetResult_Response() }
  }
}






#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__MoveBall_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to boccia_interfaces__action__MoveBall_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveBall_SendGoal;

impl rosidl_runtime_rs::Service for MoveBall_SendGoal {
    type Request = MoveBall_SendGoal_Request;
    type Response = MoveBall_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__MoveBall_SendGoal() }
    }
}




#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__MoveBall_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to boccia_interfaces__action__MoveBall_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveBall_GetResult;

impl rosidl_runtime_rs::Service for MoveBall_GetResult {
    type Request = MoveBall_GetResult_Request;
    type Response = MoveBall_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__MoveBall_GetResult() }
    }
}




#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__ThrowBall_SendGoal() -> *const std::ffi::c_void;
}

// Corresponds to boccia_interfaces__action__ThrowBall_SendGoal
#[allow(missing_docs, non_camel_case_types)]
pub struct ThrowBall_SendGoal;

impl rosidl_runtime_rs::Service for ThrowBall_SendGoal {
    type Request = ThrowBall_SendGoal_Request;
    type Response = ThrowBall_SendGoal_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__ThrowBall_SendGoal() }
    }
}




#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__ThrowBall_GetResult() -> *const std::ffi::c_void;
}

// Corresponds to boccia_interfaces__action__ThrowBall_GetResult
#[allow(missing_docs, non_camel_case_types)]
pub struct ThrowBall_GetResult;

impl rosidl_runtime_rs::Service for ThrowBall_GetResult {
    type Request = ThrowBall_GetResult_Request;
    type Response = ThrowBall_GetResult_Response;

    fn get_type_support() -> *const std::ffi::c_void {
        // SAFETY: No preconditions for this function.
        unsafe { rosidl_typesupport_c__get_service_type_support_handle__boccia_interfaces__action__ThrowBall_GetResult() }
    }
}


