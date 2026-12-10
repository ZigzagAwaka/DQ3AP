print("Load Script EventScript_S09_DreamWaterFall_Forest")

local AP = require("Src/DQ3AP") -- AP

function EventTemplate(BeginOverlap, table, ...)
  eventInfo = EventStart(table, false)
  targetActorId = eventInfo[1]
  EventEnd(eventInfo, "")
end

function DreamWaterFall_Forest_MAIN_0_SCENE_0010_010(BeginOverlap, table, ...)
  eventInfo = EventStart(table, false)
  targetActorId = eventInfo[1]
  if GetFlag(Flag.FE950) == false then
    DreamWaterFallForestEventStart()
    -- AP
    local skip_personality_quiz = AP.GetOption("skip_personality_quiz")
    if skip_personality_quiz ~= nil and skip_personality_quiz == 1 then
      SkipPersonalityQuiz()
    end
    -- AP end
  else
    DisableEventFastForwardUI()
    CmdFadeInOnInitialFadeInPostMapTransitionNoWait(EFadingPriorityTopMost, 0.5, GetCurrentMapId())
  end
  SetFlagGopEnumProgress(FlagGOPEnumProgress.MAIN_PersonalTest_Start, true)
  EventEnd(eventInfo, "")
end

-- AP
local possible_personalities = {
  "PERSONALITY_DAYDREAMER",
  "PERSONALITY_SOCIALITE",
  "PERSONALITY_LAZYBONES",
  "PERSONALITY_SHOW-OFF",
  "PERSONALITY_PLUGGER",
  "PERSONALITY_DRUDGE",
  "PERSONALITY_TOUGH_COOKIE",
  "PERSONALITY_NARCISSIST",
  "PERSONALITY_SORE_LOSER",
  "PERSONALITY_SCATTERBRAIN",
  "PERSONALITY_STAIGHT_ARROW",
  "PERSONALITY_MULT",
  "PERSONALITY_CRYBABY",
  "PERSONALITY_LONE_WOLF",
  "PERSONALITY_LOUT",
  "PERSONALITY_FREE_SPIRIT",
  "PERSONALITY_SLIPPERY_DEVIL",
  "PERSONALITY_SHRINKING_VIOLET",
  "PERSONALITY_EGGHEAD",
  "PERSONALITY_WIMP",
  "PERSONALITY_SPOILT_BRAT",
  "PERSONALITY_PARAGON",
  "PERSONALITY_KLUTZ",
  "PERSONALITY_THUG",
  "PERSONALITY_IDEALIST",
  "PERSONALITY_DAREDEVIL",
  "PERSONALITY_LOTHARIO",
  "PERSONALITY_WIT",
  "PERSONALITY_CLOWN",
  "PERSONALITY_GOOD_EGG",
  "PERSONALITY_HAPPY_CAMPER",
}

function SkipPersonalityQuiz()
  AP.Log("DreamWaterFall_Forest_MAIN_0_SCENE_0010_010: Skipping personality quiz")
  DisableEventFastForwardUI()
  -- Set all story flags up until the hero leaves their house
  SetFlag(Flag.FD20, true)
  SetFlag(Flag.FE97, true)
  SetSysInfo(SysInfo.VE0, 0)
  SetSysInfo(SysInfo.VA0, 1)
  SetFlag(Flag.FE728, true)
  SetFlagGopEnumProgress(FlagGOPEnumProgress.MAIN_ALIAHAN_Wake, true)
  -- Preload Aliahan town map
  local nextMap = "MAPLIST_C01F0101"
  RequestLoading(nextMap)
  -- Sets a random personality
  local personality = possible_personalities[math.random(#possible_personalities)]
  if personality == "PERSONALITY_LOTHARIO" and CheckHeroGender() == false then
    personality = "PERSONALITY_VAMP"
  end
  ChangePartyMemberPersonality(0, personality)
  ApplyHeroInitStatus()
  -- Teleportation animation
  CmdStartTravelDoor(true, true)
  CmdFadeOut(EFadingPriorityTopMost, 0.5)
  -- Load the map: it will play the "leave house" cutscene that will also be skipped, so the hero will spawn directly near the castle
  ChangeMap(nextMap, "FromHouse1", ORIENTATION_DOWN)
end
-- AP end

function DreamWaterFallForestEventStart()
  CmdFadeInOnInitialFadeInPostMapTransitionNoWait(EFadingPriorityTopMost, 0, GetCurrentMapId())
  CmdFadeOut(EFadingPriorityWhiteTopMost, 0)
  local partyMoveX = 300
  local partyMoveZ = 1000
  local initPos = {
    X = 1038,
    Y = 1550,
    Z = 292
  }
  local cameraPos = {
    X = initPos.X,
    Y = initPos.Y,
    Z = initPos.Z + 50
  }
  local cameraDistance = 1600
  local cameraAngle = {
    Yaw = 0,
    Pitch = -5,
    Roll = 0
  }
  local partyMoveSpeed = 100
  local cameraMoveTime1 = partyMoveZ / partyMoveSpeed
  local cameraMoveTime2 = 1 + partyMoveX / partyMoveSpeed
  local fadeTime = partyMoveZ / partyMoveSpeed
  SetPlayerLocation(initPos)
  Wait(0.1)
  TurnParty(1, 0)
  Wait(0.1)
  SpawnPartyClone(true, false, false, false)
  CmdSetNpcAnimation("Party1", AnimationType.Act27, 1, EFlipbookPlayTypeStopEnd, true)
  CmdChangeStageCameraToGlobalPoint(cameraPos.X, cameraPos.Y, cameraPos.Z + partyMoveZ, CAMERA_BLEND_LINEAR, 0, 0, cameraDistance, cameraAngle)
  FadeIn(EFadingPriorityWhiteTopMost, fadeTime)
  CmdChangeStageCameraToGlobalPoint(cameraPos.X, cameraPos.Y, cameraPos.Z, CAMERA_BLEND_EASE_IN_OUT, cameraMoveTime1, 2, cameraDistance, cameraAngle)
  WaitFadeIn(EFadingPriorityWhiteTopMost)
  Wait(0.5)
  CmdSetNpcAnimation("Party1", AnimationType.Act28, 1, EFlipbookPlayTypeAutoResetIdle, false)
  Wait(1)
  CmdSpawnMangaIcon("Party1", "FIELD_EFX2D_SURPRISE")
  Wait(0.5)
  CmdSetNpcAnimation("Party1", AnimationType.Act29, 1, EFlipbookPlayTypeAutoResetIdle, false)
  Wait(0.3)
  CmdTurnNpc("Party1", NPC_D_LOW)
  Wait(1)
  CmdSetNpcAnimation("Party1", AnimationType.Act30, 1, EFlipbookPlayTypeStopEnd, true)
  Wait(0.5)
  SpawnMangaIcon("Party1", "FIELD_EFX2D_THINK")
  Wait(1.5)
  CloseMangaIconAll("Party1")
  Wait(1)
  CmdTurnNpc("Party1", NPC_D_UP)
  Wait(0.5)
  MoveNpcRelative("Party1", {
    X = partyMoveX,
    Y = 0,
    Z = 0
  }, partyMoveSpeed)
  CmdChangeStageCameraToGlobalPoint(cameraPos.X + partyMoveX, cameraPos.Y, cameraPos.Z, CAMERA_BLEND_EASE_IN_OUT, cameraMoveTime2, 2, cameraDistance, cameraAngle)
  WaitMoveNpc("Party1")
  DestroyPartyClone()
  CmdChangeTraceCamera(CAMERA_BLEND_EASE_IN_OUT, 1.5, 2)
  CmdCallTutorialUI("INFORMATION_DASH")
  SetFlag(Flag.FE950, true)
  RequestAutoSaveFromEvent()
end
