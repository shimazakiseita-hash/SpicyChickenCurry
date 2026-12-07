
#[cfg(feature = "serde")]
use serde::{Deserialize, Serialize};



// Corresponds to boccia_interfaces__action__MoveBall_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_Goal {
    /// 動かすボール (検出結果の Ball をそのまま入れる)
    pub ball: super::msg::Ball,

    /// 目標位置 (target_frame の座標系、z は無視してコート面に置く)
    pub target: geometry_msgs::msg::Point,


    // This member is not documented.
    #[allow(missing_docs)]
    pub target_frame: std::string::String,


    // This member is not documented.
    #[allow(missing_docs)]
    pub mode: u8,

    /// 他のボール (動かすボール以外). アームはこれらを障害物として避け、
    /// 指が他のボールに当たらない手首の向きを選ぶ. 位置は ball と同じ座標系 (base_link)
    pub obstacles: Vec<super::msg::Ball>,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_Goal {
  type RmwMsg = super::action::rmw::MoveBall_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        ball: super::msg::Ball::into_rmw_message(std::borrow::Cow::Owned(msg.ball)).into_owned(),
        target: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.target)).into_owned(),
        target_frame: msg.target_frame.as_str().into(),
        mode: msg.mode,
        obstacles: msg.obstacles
          .into_iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        ball: super::msg::Ball::into_rmw_message(std::borrow::Cow::Borrowed(&msg.ball)).into_owned(),
        target: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target)).into_owned(),
        target_frame: msg.target_frame.as_str().into(),
      mode: msg.mode,
        obstacles: msg.obstacles
          .iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      ball: super::msg::Ball::from_rmw_message(msg.ball),
      target: geometry_msgs::msg::Point::from_rmw_message(msg.target),
      target_frame: msg.target_frame.to_string(),
      mode: msg.mode,
      obstacles: msg.obstacles
          .into_iter()
          .map(super::msg::Ball::from_rmw_message)
          .collect(),
    }
  }
}


// Corresponds to boccia_interfaces__action__MoveBall_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

}



impl Default for MoveBall_Result {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_Result::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_Result {
  type RmwMsg = super::action::rmw::MoveBall_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
    }
  }
}


// Corresponds to boccia_interfaces__action__MoveBall_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub stage: std::string::String,

}



impl Default for MoveBall_Feedback {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_Feedback {
  type RmwMsg = super::action::rmw::MoveBall_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        stage: msg.stage.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        stage: msg.stage.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      stage: msg.stage.to_string(),
    }
  }
}


// Corresponds to boccia_interfaces__action__MoveBall_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::MoveBall_Feedback,

}



impl Default for MoveBall_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_FeedbackMessage {
  type RmwMsg = super::action::rmw::MoveBall_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::MoveBall_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::MoveBall_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::MoveBall_Feedback::from_rmw_message(msg.feedback),
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_Goal

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_Goal {
    /// 投げるボール (ふつうはコートの外の「ボール置き場」にあるもの)
    pub ball: super::msg::Ball,

    /// 他のボール (つかみに行くときに避ける)
    pub obstacles: Vec<super::msg::Ball>,


    // This member is not documented.
    #[allow(missing_docs)]
    pub style: u8,

    /// 狙って投げるか. true なら target に落ちるように、投げ方などをサーバが決める
    pub aim: bool,

    /// 落としたい位置 (base_link. z は使わない)
    pub target: geometry_msgs::msg::Point,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_Goal::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_Goal {
  type RmwMsg = super::action::rmw::ThrowBall_Goal;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        ball: super::msg::Ball::into_rmw_message(std::borrow::Cow::Owned(msg.ball)).into_owned(),
        obstacles: msg.obstacles
          .into_iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Owned(elem)).into_owned())
          .collect(),
        style: msg.style,
        aim: msg.aim,
        target: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.target)).into_owned(),
        direction: msg.direction,
        swing_speed: msg.swing_speed,
        release_tilt: msg.release_tilt,
        release_lead: msg.release_lead,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        ball: super::msg::Ball::into_rmw_message(std::borrow::Cow::Borrowed(&msg.ball)).into_owned(),
        obstacles: msg.obstacles
          .iter()
          .map(|elem| super::msg::Ball::into_rmw_message(std::borrow::Cow::Borrowed(elem)).into_owned())
          .collect(),
      style: msg.style,
      aim: msg.aim,
        target: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.target)).into_owned(),
      direction: msg.direction,
      swing_speed: msg.swing_speed,
      release_tilt: msg.release_tilt,
      release_lead: msg.release_lead,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      ball: super::msg::Ball::from_rmw_message(msg.ball),
      obstacles: msg.obstacles
          .into_iter()
          .map(super::msg::Ball::from_rmw_message)
          .collect(),
      style: msg.style,
      aim: msg.aim,
      target: geometry_msgs::msg::Point::from_rmw_message(msg.target),
      direction: msg.direction,
      swing_speed: msg.swing_speed,
      release_tilt: msg.release_tilt,
      release_lead: msg.release_lead,
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_Result

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_Result {

    // This member is not documented.
    #[allow(missing_docs)]
    pub success: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub message: std::string::String,

    /// 指が実際に開き始めたときの tilt の角度 (release_tilt とのずれが、離すタイミングのずれ)
    pub actual_release_tilt: f64,

    /// 離した瞬間のボールの位置・速度から計算した、落ちる位置の予想 (base_link)
    /// (指が開く遅れなどを入れていないので、実際とは数 cm ずれる)
    pub predicted_landing: geometry_msgs::msg::Point,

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
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_Result::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_Result {
  type RmwMsg = super::action::rmw::ThrowBall_Result;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        success: msg.success,
        message: msg.message.as_str().into(),
        actual_release_tilt: msg.actual_release_tilt,
        predicted_landing: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Owned(msg.predicted_landing)).into_owned(),
        style: msg.style,
        direction: msg.direction,
        swing_speed: msg.swing_speed,
        release_tilt: msg.release_tilt,
        expected_spread: msg.expected_spread,
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      success: msg.success,
        message: msg.message.as_str().into(),
      actual_release_tilt: msg.actual_release_tilt,
        predicted_landing: geometry_msgs::msg::Point::into_rmw_message(std::borrow::Cow::Borrowed(&msg.predicted_landing)).into_owned(),
      style: msg.style,
      direction: msg.direction,
      swing_speed: msg.swing_speed,
      release_tilt: msg.release_tilt,
      expected_spread: msg.expected_spread,
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      success: msg.success,
      message: msg.message.to_string(),
      actual_release_tilt: msg.actual_release_tilt,
      predicted_landing: geometry_msgs::msg::Point::from_rmw_message(msg.predicted_landing),
      style: msg.style,
      direction: msg.direction,
      swing_speed: msg.swing_speed,
      release_tilt: msg.release_tilt,
      expected_spread: msg.expected_spread,
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_Feedback

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_Feedback {

    // This member is not documented.
    #[allow(missing_docs)]
    pub stage: std::string::String,

}



impl Default for ThrowBall_Feedback {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_Feedback::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_Feedback {
  type RmwMsg = super::action::rmw::ThrowBall_Feedback;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        stage: msg.stage.as_str().into(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        stage: msg.stage.as_str().into(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      stage: msg.stage.to_string(),
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_FeedbackMessage

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_FeedbackMessage {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub feedback: super::action::ThrowBall_Feedback,

}



impl Default for ThrowBall_FeedbackMessage {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_FeedbackMessage::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_FeedbackMessage {
  type RmwMsg = super::action::rmw::ThrowBall_FeedbackMessage;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        feedback: super::action::ThrowBall_Feedback::into_rmw_message(std::borrow::Cow::Owned(msg.feedback)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        feedback: super::action::ThrowBall_Feedback::into_rmw_message(std::borrow::Cow::Borrowed(&msg.feedback)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      feedback: super::action::ThrowBall_Feedback::from_rmw_message(msg.feedback),
    }
  }
}






// Corresponds to boccia_interfaces__action__MoveBall_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::MoveBall_Goal,

}



impl Default for MoveBall_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_SendGoal_Request {
  type RmwMsg = super::action::rmw::MoveBall_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::MoveBall_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::MoveBall_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::MoveBall_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to boccia_interfaces__action__MoveBall_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for MoveBall_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_SendGoal_Response {
  type RmwMsg = super::action::rmw::MoveBall_SendGoal_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        accepted: msg.accepted,
        stamp: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.stamp)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      accepted: msg.accepted,
        stamp: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.stamp)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      accepted: msg.accepted,
      stamp: builtin_interfaces::msg::Time::from_rmw_message(msg.stamp),
    }
  }
}


// Corresponds to boccia_interfaces__action__MoveBall_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for MoveBall_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_GetResult_Request {
  type RmwMsg = super::action::rmw::MoveBall_GetResult_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
    }
  }
}


// Corresponds to boccia_interfaces__action__MoveBall_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct MoveBall_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::MoveBall_Result,

}



impl Default for MoveBall_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::MoveBall_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for MoveBall_GetResult_Response {
  type RmwMsg = super::action::rmw::MoveBall_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::MoveBall_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::MoveBall_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::MoveBall_Result::from_rmw_message(msg.result),
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_SendGoal_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_SendGoal_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,


    // This member is not documented.
    #[allow(missing_docs)]
    pub goal: super::action::ThrowBall_Goal,

}



impl Default for ThrowBall_SendGoal_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_SendGoal_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_SendGoal_Request {
  type RmwMsg = super::action::rmw::ThrowBall_SendGoal_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
        goal: super::action::ThrowBall_Goal::into_rmw_message(std::borrow::Cow::Owned(msg.goal)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
        goal: super::action::ThrowBall_Goal::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
      goal: super::action::ThrowBall_Goal::from_rmw_message(msg.goal),
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_SendGoal_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_SendGoal_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub accepted: bool,


    // This member is not documented.
    #[allow(missing_docs)]
    pub stamp: builtin_interfaces::msg::Time,

}



impl Default for ThrowBall_SendGoal_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_SendGoal_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_SendGoal_Response {
  type RmwMsg = super::action::rmw::ThrowBall_SendGoal_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        accepted: msg.accepted,
        stamp: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Owned(msg.stamp)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      accepted: msg.accepted,
        stamp: builtin_interfaces::msg::Time::into_rmw_message(std::borrow::Cow::Borrowed(&msg.stamp)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      accepted: msg.accepted,
      stamp: builtin_interfaces::msg::Time::from_rmw_message(msg.stamp),
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_GetResult_Request

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_GetResult_Request {

    // This member is not documented.
    #[allow(missing_docs)]
    pub goal_id: unique_identifier_msgs::msg::UUID,

}



impl Default for ThrowBall_GetResult_Request {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_GetResult_Request::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_GetResult_Request {
  type RmwMsg = super::action::rmw::ThrowBall_GetResult_Request;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Owned(msg.goal_id)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        goal_id: unique_identifier_msgs::msg::UUID::into_rmw_message(std::borrow::Cow::Borrowed(&msg.goal_id)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      goal_id: unique_identifier_msgs::msg::UUID::from_rmw_message(msg.goal_id),
    }
  }
}


// Corresponds to boccia_interfaces__action__ThrowBall_GetResult_Response

// This struct is not documented.
#[allow(missing_docs)]

#[allow(non_camel_case_types)]
#[cfg_attr(feature = "serde", derive(Deserialize, Serialize))]
#[derive(Clone, Debug, PartialEq, PartialOrd)]
pub struct ThrowBall_GetResult_Response {

    // This member is not documented.
    #[allow(missing_docs)]
    pub status: i8,


    // This member is not documented.
    #[allow(missing_docs)]
    pub result: super::action::ThrowBall_Result,

}



impl Default for ThrowBall_GetResult_Response {
  fn default() -> Self {
    <Self as rosidl_runtime_rs::Message>::from_rmw_message(super::action::rmw::ThrowBall_GetResult_Response::default())
  }
}

impl rosidl_runtime_rs::Message for ThrowBall_GetResult_Response {
  type RmwMsg = super::action::rmw::ThrowBall_GetResult_Response;

  fn into_rmw_message(msg_cow: std::borrow::Cow<'_, Self>) -> std::borrow::Cow<'_, Self::RmwMsg> {
    match msg_cow {
      std::borrow::Cow::Owned(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
        status: msg.status,
        result: super::action::ThrowBall_Result::into_rmw_message(std::borrow::Cow::Owned(msg.result)).into_owned(),
      }),
      std::borrow::Cow::Borrowed(msg) => std::borrow::Cow::Owned(Self::RmwMsg {
      status: msg.status,
        result: super::action::ThrowBall_Result::into_rmw_message(std::borrow::Cow::Borrowed(&msg.result)).into_owned(),
      })
    }
  }

  fn from_rmw_message(msg: Self::RmwMsg) -> Self {
    Self {
      status: msg.status,
      result: super::action::ThrowBall_Result::from_rmw_message(msg.result),
    }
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






#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__boccia_interfaces__action__MoveBall() -> *const std::ffi::c_void;
}

// Corresponds to boccia_interfaces__action__MoveBall
#[allow(missing_docs, non_camel_case_types)]
pub struct MoveBall;

impl rosidl_runtime_rs::Action for MoveBall {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = MoveBall_Goal;

  /// The result message defined in the action definition.
  type Result = MoveBall_Result;

  /// The feedback message defined in the action definition.
  type Feedback = MoveBall_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::MoveBall_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::MoveBall_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::MoveBall_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__boccia_interfaces__action__MoveBall() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::MoveBall_Goal,
  ) -> super::action::rmw::MoveBall_SendGoal_Request {
   super::action::rmw::MoveBall_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::MoveBall_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::MoveBall_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::MoveBall_SendGoal_Response {
   super::action::rmw::MoveBall_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::MoveBall_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::MoveBall_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::MoveBall_Feedback,
  ) -> super::action::rmw::MoveBall_FeedbackMessage {
    let mut message = super::action::rmw::MoveBall_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::MoveBall_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::MoveBall_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::MoveBall_GetResult_Request {
   super::action::rmw::MoveBall_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::MoveBall_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::MoveBall_Result,
  ) -> super::action::rmw::MoveBall_GetResult_Response {
   super::action::rmw::MoveBall_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::MoveBall_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::MoveBall_Result,
  ) {
    (response.status, response.result)
  }
}




#[link(name = "boccia_interfaces__rosidl_typesupport_c")]
extern "C" {
    fn rosidl_typesupport_c__get_action_type_support_handle__boccia_interfaces__action__ThrowBall() -> *const std::ffi::c_void;
}

// Corresponds to boccia_interfaces__action__ThrowBall
#[allow(missing_docs, non_camel_case_types)]
pub struct ThrowBall;

impl rosidl_runtime_rs::Action for ThrowBall {
  // --- Associated types for client library users ---
  /// The goal message defined in the action definition.
  type Goal = ThrowBall_Goal;

  /// The result message defined in the action definition.
  type Result = ThrowBall_Result;

  /// The feedback message defined in the action definition.
  type Feedback = ThrowBall_Feedback;

  // --- Associated types for client library implementation ---
  /// The feedback message with generic fields which wraps the feedback message.
  type FeedbackMessage = super::action::ThrowBall_FeedbackMessage;

  /// The send_goal service using a wrapped version of the goal message as a request.
  type SendGoalService = super::action::ThrowBall_SendGoal;

  /// The generic service to cancel a goal.
  type CancelGoalService = action_msgs::srv::rmw::CancelGoal;

  /// The get_result service using a wrapped version of the result message as a response.
  type GetResultService = super::action::ThrowBall_GetResult;

  // --- Methods for client library implementation ---
  fn get_type_support() -> *const std::ffi::c_void {
    // SAFETY: No preconditions for this function.
    unsafe { rosidl_typesupport_c__get_action_type_support_handle__boccia_interfaces__action__ThrowBall() }
  }

  fn create_goal_request(
    goal_id: &[u8; 16],
    goal: super::action::rmw::ThrowBall_Goal,
  ) -> super::action::rmw::ThrowBall_SendGoal_Request {
   super::action::rmw::ThrowBall_SendGoal_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
      goal,
    }
  }

  fn split_goal_request(
    request: super::action::rmw::ThrowBall_SendGoal_Request,
  ) -> (
    [u8; 16],
   super::action::rmw::ThrowBall_Goal,
  ) {
    (request.goal_id.uuid, request.goal)
  }

  fn create_goal_response(
    accepted: bool,
    stamp: (i32, u32),
  ) -> super::action::rmw::ThrowBall_SendGoal_Response {
   super::action::rmw::ThrowBall_SendGoal_Response {
      accepted,
      stamp: builtin_interfaces::msg::rmw::Time {
        sec: stamp.0,
        nanosec: stamp.1,
      },
    }
  }

  fn get_goal_response_accepted(
    response: &super::action::rmw::ThrowBall_SendGoal_Response,
  ) -> bool {
    response.accepted
  }

  fn get_goal_response_stamp(
    response: &super::action::rmw::ThrowBall_SendGoal_Response,
  ) -> (i32, u32) {
    (response.stamp.sec, response.stamp.nanosec)
  }

  fn create_feedback_message(
    goal_id: &[u8; 16],
    feedback: super::action::rmw::ThrowBall_Feedback,
  ) -> super::action::rmw::ThrowBall_FeedbackMessage {
    let mut message = super::action::rmw::ThrowBall_FeedbackMessage::default();
    message.goal_id.uuid = *goal_id;
    message.feedback = feedback;
    message
  }

  fn split_feedback_message(
    feedback: super::action::rmw::ThrowBall_FeedbackMessage,
  ) -> (
    [u8; 16],
   super::action::rmw::ThrowBall_Feedback,
  ) {
    (feedback.goal_id.uuid, feedback.feedback)
  }

  fn create_result_request(
    goal_id: &[u8; 16],
  ) -> super::action::rmw::ThrowBall_GetResult_Request {
   super::action::rmw::ThrowBall_GetResult_Request {
      goal_id: unique_identifier_msgs::msg::rmw::UUID { uuid: *goal_id },
    }
  }

  fn get_result_request_uuid(
    request: &super::action::rmw::ThrowBall_GetResult_Request,
  ) -> &[u8; 16] {
    &request.goal_id.uuid
  }

  fn create_result_response(
    status: i8,
    result: super::action::rmw::ThrowBall_Result,
  ) -> super::action::rmw::ThrowBall_GetResult_Response {
   super::action::rmw::ThrowBall_GetResult_Response {
      status,
      result,
    }
  }

  fn split_result_response(
    response: super::action::rmw::ThrowBall_GetResult_Response
  ) -> (
    i8,
   super::action::rmw::ThrowBall_Result,
  ) {
    (response.status, response.result)
  }
}


